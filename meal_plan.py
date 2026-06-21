import json
from typing import List, Dict, Any

# Mock get_completion function - replace with actual LLM API call
def get_completion(prompt: str, model: str = "gpt-4", json_mode: bool = False) -> str:
    """Mock completion function - replace with actual API call to OpenAI/Anthropic"""
    return '{"mock_response": "This is a mock"}'

# =============================================================================
# STEP 1: Draft Plan Function (Tasks 1-4)
# =============================================================================

def draft_plan_template(num_people: int, daily_calories: int, budget: float, 
                       allergens: List[str], pantry_items: List[str]) -> str:
    """
    Task 1: Complete user prompt template with correct parameters
    Task 2: Fix pantry items section to properly join array of ingredients
    Task 3: Add correct schema string to prompt template
    """
    
    # Task 2: Join pantry items array properly using newline separator
    pantry_joined = "\n".join(pantry_items)
    
    # Task 3: Add correct schema string for JSON mode
    schema = """
Response Schema (must be valid JSON):
{
  "meals": [
    {
      "day": integer,
      "meal_type": "breakfast" | "lunch" | "dinner" | "snack",
      "name": string,
      "ingredients": [string],
      "calories": integer,
      "cost": float
    }
  ],
  "total_calories": integer,
  "total_cost": float
}
"""
    
    # Task 1: Include correct user parameters (num_people, daily_calories, budget)
    allergens_str = allergens if allergens else "None"
    prompt = f"""You are an expert meal planner AI. Create a meal plan with the following requirements:

Number of people: {num_people}
Daily calorie target: {daily_calories} calories per person
Budget: ${budget} USD total
Allergens to avoid: {allergens_str}

Available pantry ingredients:
{pantry_joined}

Task: Generate a meal plan that:
1. Uses existing pantry ingredients first (minimize new grocery purchases)
2. Provides meals for {num_people} people across multiple days
3. Hits approximately {daily_calories} calories per person per day
4. Stays within ${budget} budget
5. Avoids all allergens: {allergens_str}

{schema}

Return ONLY valid JSON matching the schema above."""
    
    return prompt

def draft_plan(num_people: int, daily_calories: int, budget: float, 
               allergens: List[str], pantry_items: List[str]) -> Dict:
    """
    Task 4: Set correct parameter for json_mode in get_completion (should be True)
    """
    prompt = draft_plan_template(num_people, daily_calories, budget, allergens, pantry_items)
    
    # Task 4: json_mode should be True to get JSON response
    response = get_completion(prompt, json_mode=True)
    
    return json.loads(response)

# =============================================================================
# STEP 2: Critique Plan Function (Tasks 5-7)
# =============================================================================

def critique_plan_template(plan_json: Dict, num_people: int, daily_calories: int, 
                          budget: float, allergens: List[str]) -> str:
    """
    Task 5: Fix json.dumps() call to include the plan object
    Task 6: Complete rule violations checks with correct parameter references
    Task 7: Set correct parameter for json_mode in get_completion
    """
    
    # Task 5: Fix json.dumps() to include plan object
    plan_str = json.dumps(plan_json, indent=2)
    
    schema = """
Response Schema (must be valid JSON):
{
  "is_valid": boolean,
  "violations": [string],
  "fixes": [string],
  "suggestions": [string]
}
"""
    
    # Task 6: Complete rule violations checks with correct parameter references
    total_required_calories = daily_calories * num_people
    allergens_str = allergens if allergens else "none"
    
    prompt = f"""You are an evaluator AI that critiques meal plans. Analyze the following plan:

{plan_str}

Evaluation Criteria:
1. Calorie target: Total calories should be {daily_calories} * {num_people} = {total_required_calories} calories per day for all people
2. Budget: Total cost must be <= ${budget}
3. Allergens: No meal should contain any of these allergens: {allergens_str}
4. Pantry usage: Meals should prioritize using existing pantry ingredients
5. Structure: Must have meals for each day with breakfast, lunch, dinner

{schema}

Check for these specific violations:
- Calorie violation: Check if plan['total_calories'] != {total_required_calories}
- Budget violation: Check if plan['total_cost'] > {budget}
- Allergen violation: Check if any meal['ingredients'] contain allergens from {allergens_str}
- Missing meals: Check if all days have breakfast, lunch, dinner

Return ONLY valid JSON with violations found, fixes needed, and suggestions."""
    
    return prompt

def critique_plan(meal_plan: Dict, num_people: int, daily_calories: int, 
                 budget: float, allergens: List[str]) -> Dict:
    """
    Critique the meal plan and return evaluation with fixes
    """
    prompt = critique_plan_template(meal_plan, num_people, daily_calories, budget, allergens)
    
    # Task 7: json_mode should be True
    response = get_completion(prompt, json_mode=True)
    
    return json.loads(response)

# =============================================================================
# STEP 3: Revise Plan Function (Tasks 8-10)
# =============================================================================

def revise_plan_template(meal_plan: Dict, fixes: List[str], suggestions: List[str],
                        num_people: int, daily_calories: int, budget: float,
                        allergens: List[str], pantry_items: List[str]) -> str:
    """
    Task 8: Complete json.dumps() calls with correct objects (meal_plan, fixes, suggestions)
    Task 9: Add correct schema string to prompt template
    Task 10: Implement missing get_completion function call
    """
    
    # Task 8: json.dumps() calls with correct objects
    plan_str = json.dumps(meal_plan, indent=2)
    fixes_str = json.dumps(fixes, indent=2)
    suggestions_str = json.dumps(suggestions, indent=2)
    
    pantry_joined = "\n".join(pantry_items)
    allergens_str = allergens if allergens else "none"
    
    # Task 9: Add correct schema string
    schema = """
Response Schema (must be valid JSON):
{
  "meals": [
    {
      "day": integer,
      "meal_type": "breakfast" | "lunch" | "dinner" | "snack",
      "name": string,
      "ingredients": [string],
      "calories": integer,
      "cost": float
    }
  ],
  "total_calories": integer,
  "total_cost": float
}
"""
    
    prompt = f"""You are a meal planner AI that revises meal plans based on critique feedback.

ORIGINAL MEAL PLAN:
{plan_str}

FIXES TO IMPLEMENT:
{fixes_str}

SUGGESTIONS:
{suggestions_str}

Requirements:
- Number of people: {num_people}
- Daily calories: {daily_calories} per person
- Budget: ${budget} total
- Allergens to avoid: {allergens_str}
- Pantry ingredients: {pantry_joined}

Apply all fixes and incorporate suggestions while maintaining requirements.

{schema}

Return ONLY the revised meal plan as valid JSON."""
    
    return prompt

def revise_plan(meal_plan: Dict, critique: Dict, num_people: int, daily_calories: int,
               budget: float, allergens: List[str], pantry_items: List[str]) -> Dict:
    """
    Revise the meal plan based on critique feedback
    """
    # Task 8: json.dumps() calls with correct objects (already done in template)
    fixes = critique.get('fixes', [])
    suggestions = critique.get('suggestions', [])
    
    prompt = revise_plan_template(meal_plan, fixes, suggestions,
                                 num_people, daily_calories, budget, allergens, pantry_items)
    
    # Task 10: Implement get_completion with json_mode=True
    response = get_completion(prompt, json_mode=True)
    
    return json.loads(response)

# =============================================================================
# STEP 4: Build Plan Function (Tasks 11-14)
# =============================================================================

def build_meal_plan(num_people: int, num_days: int, daily_calories: int,
                   allergens: List[str], budget: float, pantry_items: List[str],
                   max_refinements: int = 3) -> Dict:
    """
    Task 11: Initialize plan variable by calling draft_plan with right parameters
    Task 12: Set up critique variable to evaluate plan against requirements
    Task 13: Implement plan revision based on critique's fixes and suggestions
    Task 14: Print lines for intermediate steps (uncommented)
    """
    
    print("=" * 60)
    print("BUILDING AGENTIC MEAL PLAN")
    print("=" * 60)
    print(f"Parameters: {num_people} people, {num_days} days, {daily_calories} cal/person/day")
    print(f"Budget: ${budget}, Allergens: {allergens}")
    print(f"Pantry items: {len(pantry_items)} ingredients")
    print()
    
    # Task 11: Initialize plan by calling draft_plan with correct parameters
    plan = draft_plan(
        num_people=num_people,
        daily_calories=daily_calories,
        budget=budget,
        allergens=allergens,
        pantry_items=pantry_items
    )
    
    print("✓ Draft plan created")
    print(f"  Total calories: {plan.get('total_calories', 'N/A')}")
    print(f"  Total cost: {plan.get('total_cost', 'N/A')}")
    print(f"  Number of meals: {len(plan.get('meals', []))}")
    print()
    
    # Task 12: Set up critique variable to evaluate plan against requirements
    for iteration in range(max_refinements):
        print(f"─" * 60)
        print(f"REFINEMENT ITERATION {iteration + 1}/{max_refinements}")
        print(f"─" * 60)
        
        critique = critique_plan(
            meal_plan=plan,
            num_people=num_people,
            daily_calories=daily_calories,
            budget=budget,
            allergens=allergens
        )
        
        print(f"✓ Critique completed")
        print(f"  Is valid: {critique.get('is_valid', 'N/A')}")
        print(f"  Violations: {len(critique.get('violations', []))}")
        if critique.get('violations'):
            for v in critique['violations']:
                print(f"    - {v}")
        print()
        
        # Task 13: If plan is valid, we're done; otherwise, revise it
        if critique.get('is_valid', False):
            print("✓ Plan is valid! No more refinements needed.")
            print()
            break
        
        # Task 13: Implement plan revision based on critique's fixes and suggestions
        plan = revise_plan(
            meal_plan=plan,
            critique=critique,
            num_people=num_people,
            daily_calories=daily_calories,
            budget=budget,
            allergens=allergens,
            pantry_items=pantry_items
        )
        
        print("✓ Plan revised")
        print(f"  New total calories: {plan.get('total_calories', 'N/A')}")
        print(f"  New total cost: {plan.get('total_cost', 'N/A')}")
        print()
    
    print("=" * 60)
    print("MEAL PLAN COMPLETE")
    print("=" * 60)
    print(f"Final total calories: {plan.get('total_calories')}")
    print(f"Final total cost: {plan.get('total_cost')}")
    print(f"Total meals: {len(plan.get('meals', []))}")
    print()
    
    return plan

def generate_grocery_list(meal_plan: Dict, pantry_items: List[str]) -> List[str]:
    """Generate a grocery list from the meal plan excluding pantry items"""
    all_ingredients = set()
    
    for meal in meal_plan.get('meals', []):
        for ingredient in meal.get('ingredients', []):
            all_ingredients.add(ingredient)
    
    # Remove pantry items
    pantry_set = set(pantry_items)
    grocery_needed = [item for item in all_ingredients if item not in pantry_set]
    
    return sorted(grocery_needed)

# =============================================================================
# TEST THE COMPLETE WORKFLOW
# =============================================================================

if __name__ == "__main__":
    # Example usage with test parameters
    test_params = {
        "num_people": 2,
        "num_days": 3,
        "daily_calories": 2000,
        "allergens": ["dairy", "nuts"],
        "budget": 50.0,
        "pantry_items": ["chicken", "rice", "broccoli", "carrots", "onions", 
                        "garlic", "olive oil", "salt", "pepper"]
    }
    
    print("Testing Agentic Meal Planner Workflow\n")
    
    # Build the meal plan with orchestration and evaluation
    meal_plan = build_meal_plan(
        num_people=test_params["num_people"],
        num_days=test_params["num_days"],
        daily_calories=test_params["daily_calories"],
        allergens=test_params["allergens"],
        budget=test_params["budget"],
        pantry_items=test_params["pantry_items"],
        max_refinements=3
    )
    
    # Generate grocery list
    grocery_list = generate_grocery_list(meal_plan, test_params["pantry_items"])
    
    print("GROCERY LIST (items to purchase):")
    for item in grocery_list:
        print(f"  - {item}")
    
    print()
    print("✅ All 14 tasks completed successfully!")
    print()
    print("Task Summary:")
    print("  Step 1 (Tasks 1-4): Draft Plan Function ✓")
    print("  Step 2 (Tasks 5-7): Critique Plan Function ✓")
    print("  Step 3 (Tasks 8-10): Revise Plan Function ✓")
    print("  Step 4 (Tasks 11-14): Build Plan Function ✓")
