import json
from typing import List, Dict, Any
from datetime import datetime

# =============================================================================
# PART 1: CALORIE TRACKER - Log what you eat and calculate calories
# =============================================================================

class CalorieTracker:
    """Track your daily food intake and calculate total calories"""
    
    def __init__(self):
        self.food_database = {
            # Proteins
            "chicken breast": 165,
            "chicken": 165,
            "turkey": 135,
            "beef": 250,
            "steak": 270,
            "pork": 230,
            "salmon": 208,
            "tilapia": 100,
            "tuna": 180,
            "egg": 70,
            "eggs": 70,
            "egg whites": 25,
            "greek yogurt": 130,
            "yogurt": 150,
            "cottage cheese": 180,
            "tofu": 180,
            "tempeh": 300,
            "beans": 210,
            "black beans": 210,
            "chickpeas": 210,
            "lentils": 230,
            
            # Carbohydrates
            "rice": 200,
            "white rice": 200,
            "brown rice": 215,
            "quinoa": 220,
            "oats": 350,
            "oatmeal": 350,
            "bread": 80,
            "whole wheat bread": 70,
            "pasta": 200,
            "whole wheat pasta": 180,
            "potato": 160,
            "sweet potato": 115,
            "corn": 100,
            "bowl of rice": 200,
            
            # Vegetables
            "broccoli": 55,
            "carrots": 50,
            "spinach": 7,
            "kale": 35,
            "lettuce": 5,
            "cucumber": 16,
            "tomato": 20,
            "onion": 40,
            "garlic": 5,
            "bell pepper": 30,
            "zucchini": 20,
            "asparagus": 20,
            "cauliflower": 25,
            "cabbage": 25,
            "mushroom": 20,
            "green beans": 35,
            "peas": 80,
            "avocado": 160,
            
            # Fruits
            "apple": 95,
            "banana": 105,
            "orange": 60,
            "strawberries": 50,
            "blueberries": 80,
            "raspberries": 65,
            "grapes": 100,
            "mango": 140,
            "pineapple": 80,
            "watermelon": 45,
            "pear": 100,
            "peach": 40,
            "plum": 30,
            "kiwi": 60,
            "cherries": 100,
            "dried apricot": 50,
            
            # Nuts & Seeds
            "almonds": 160,
            "walnuts": 180,
            "cashews": 160,
            "pecans": 170,
            "pistachios": 160,
            "hazelnuts": 170,
            "peanuts": 160,
            "chia seeds": 140,
            "flax seeds": 150,
            "pumpkin seeds": 170,
            "sunflower seeds": 160,
            "sesame seeds": 160,
            
            # Dairy & Alternatives
            "milk": 150,
            "almond milk": 40,
            "soy milk": 100,
            "cheddar cheese": 110,
            "mozzarella": 80,
            "parmesan": 100,
            "butter": 100,
            "cream cheese": 100,
            
            # Oils & Fats
            "olive oil": 120,
            "coconut oil": 120,
            "vegetable oil": 120,
            "butter tablespoon": 100,
            
            # Snacks & Others
            "protein bar": 200,
            "granola bar": 200,
            "crackers": 120,
            "popcorn": 100,
            "nuts": 170,
            "trail mix": 140,
            "honey": 60,
            "sugar": 5,
            "peanut butter": 190,
            "almond butter": 190,
            "jam": 50,
            "sauce": 30,
            "soy sauce": 10,
            "hot sauce": 5,
            "mayo": 100,
            "ketchup": 20,
        }
        
        self.daily_log = []
        self.total_calories = 0
    
    def add_food(self, food_name: str, quantity: float = 1.0, unit: str = "cup") -> int:
        """
        Add a food item to your daily log
        
        Args:
            food_name: Name of the food (e.g., "chicken", "rice", "apple")
            quantity: Amount consumed (default 1.0)
            unit: Unit of measurement (default "cup")
                - "cup" = 1 cup
                - "oz" = 1 ounce
                - "g" = 1 gram
                - "piece" = 1 piece/item
                - "tablespoon" = 1 tablespoon
                - "teaspoon" = 1 teaspoon
        
        Returns:
            Calories for this food item
        """
        # Normalize food name
        food_name_lower = food_name.lower().strip()
        
        # Search for food in database
        calories_per_cup = None
        for database_food, calories in self.food_database.items():
            if food_name_lower == database_food or food_name_lower in database_food:
                calories_per_cup = calories
                break
        
        if calories_per_cup is None:
            print(f"⚠️  Food '{food_name}' not found in database. Using estimate: 100 calories per cup")
            calories_per_cup = 100
        
        # Convert quantity to cups based on unit
        if unit == "oz":
            quantity_in_cups = quantity / 16  # 16 oz = 1 cup (approximate)
        elif unit == "g":
            quantity_in_cups = quantity / 240  # ~240g = 1 cup
        elif unit == "piece":
            quantity_in_cups = quantity / 1  # 1 piece = 1 unit
        elif unit == "tablespoon":
            quantity_in_cups = quantity / 16  # 16 tbsp = 1 cup
        elif unit == "teaspoon":
            quantity_in_cups = quantity / 48  # 48 tsp = 1 cup
        else:  # cup
            quantity_in_cups = quantity
        
        # Calculate calories
        calories = int(calories_per_cup * quantity_in_cups)
        
        # Add to log
        food_entry = {
            "food": food_name,
            "quantity": quantity,
            "unit": unit,
            "calories": calories,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.daily_log.append(food_entry)
        self.total_calories += calories
        
        return calories
    
    def get_daily_summary(self) -> Dict:
        """Get summary of today's food intake"""
        return {
            "total_calories": self.total_calories,
            "total_items": len(self.daily_log),
            "foods": self.daily_log
        }
    
    def print_daily_log(self):
        """Print today's food intake log"""
        print("\n" + "=" * 60)
        print("📊 YOUR DAILY CALORIE LOG")
        print("=" * 60)
        
        if not self.daily_log:
            print("No foods logged today yet!")
            return
        
        for i, entry in enumerate(self.daily_log, 1):
            print(f"{i}. {entry['food']} - {entry['quantity']} {entry['unit']} = {entry['calories']} cal")
            print(f"   ⏰ {entry['timestamp']}")
        
        print("-" * 60)
        print(f"🔥 TOTAL CALORIES: {self.total_calories}")
        print("=" * 60 + "\n")
    
    def reset_daily_log(self):
        """Reset the daily log for a new day"""
        self.daily_log = []
        self.total_calories = 0
        print("✓ Daily log reset for new day!")


# =============================================================================
# PART 2: AGENTIC MEAL PLANNER (Original Code with All 14 Tasks)
# =============================================================================

def get_completion(prompt: str, model: str = "gpt-4", json_mode: bool = False) -> str:
    """Mock completion function - replace with actual API call to OpenAI/Anthropic"""
    return '{"mock_response": "This is a mock"}'

def draft_plan_template(num_people: int, daily_calories: int, budget: float, 
                       allergens: List[str], pantry_items: List[str]) -> str:
    pantry_joined = "\n".join(pantry_items)
    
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
    prompt = draft_plan_template(num_people, daily_calories, budget, allergens, pantry_items)
    response = get_completion(prompt, json_mode=True)
    return json.loads(response)

def critique_plan_template(plan_json: Dict, num_people: int, daily_calories: int, 
                          budget: float, allergens: List[str]) -> str:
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
    prompt = critique_plan_template(meal_plan, num_people, daily_calories, budget, allergens)
    response = get_completion(prompt, json_mode=True)
    return json.loads(response)

def revise_plan_template(meal_plan: Dict, fixes: List[str], suggestions: List[str],
                        num_people: int, daily_calories: int, budget: float,
                        allergens: List[str], pantry_items: List[str]) -> str:
    plan_str = json.dumps(meal_plan, indent=2)
    fixes_str = json.dumps(fixes, indent=2)
    suggestions_str = json.dumps(suggestions, indent=2)
    
    pantry_joined = "\n".join(pantry_items)
    allergens_str = allergens if allergens else "none"
    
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
    fixes = critique.get('fixes', [])
    suggestions = critique.get('suggestions', [])
    
    prompt = revise_plan_template(meal_plan, fixes, suggestions,
                                 num_people, daily_calories, budget, allergens, pantry_items)
    response = get_completion(prompt, json_mode=True)
    return json.loads(response)

def build_meal_plan(num_people: int, num_days: int, daily_calories: int,
                   allergens: List[str], budget: float, pantry_items: List[str],
                   max_refinements: int = 3) -> Dict:
    print("=" * 60)
    print("BUILDING AGENTIC MEAL PLAN")
    print("=" * 60)
    print(f"Parameters: {num_people} people, {num_days} days, {daily_calories} cal/person/day")
    print(f"Budget: ${budget}, Allergens: {allergens}")
    print(f"Pantry items: {len(pantry_items)} ingredients")
    print()
    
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
        
        if critique.get('is_valid', False):
            print("✓ Plan is valid! No more refinements needed.")
            print()
            break
        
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
    all_ingredients = set()
    
    for meal in meal_plan.get('meals', []):
        for ingredient in meal.get('ingredients', []):
            all_ingredients.add(ingredient)
    
    pantry_set = set(pantry_items)
    grocery_needed = [item for item in all_ingredients if item not in pantry_set]
    
    return sorted(grocery_needed)


# =============================================================================
# PART 3: MAIN INTERACTIVE PROGRAM
# =============================================================================

def calorie_tracker_menu():
    """Interactive menu for tracking calories"""
    tracker = CalorieTracker()
    
    print("\n" + "=" * 60)
    print("🍎 CALORIE TRACKER - Log Your Food & Calculate Calories")
    print("=" * 60)
    
    while True:
        print("\nOptions:")
        print("  1. Add food to your log")
        print("  2. View today's calorie log")
        print("  3. Reset for new day")
        print("  4. Return to main menu")
        print("  5. Exit program")
        
        choice = input("\nChoose an option (1-5): ").strip()
        
        if choice == "1":
            print("\n" + "-" * 60)
            print("ADD FOOD")
            print("-" * 60)
            
            food = input("Food name (e.g., chicken, rice, apple): ").strip()
            
            quantity_input = input("Quantity (e.g., 1, 0.5, 2): ").strip()
            try:
                quantity = float(quantity_input)
            except:
                print("⚠️  Invalid quantity. Using 1.0")
                quantity = 1.0
            
            unit = input("Unit (cup/oz/g/piece/tablespoon/teaspoon): ").strip().lower()
            if not unit:
                unit = "cup"
            
            calories = tracker.add_food(food, quantity, unit)
            print(f"✓ Added {food} - {calories} calories")
        
        elif choice == "2":
            tracker.print_daily_log()
        
        elif choice == "3":
            tracker.reset_daily_log()
        
        elif choice == "4":
            break
        
        elif choice == "5":
            print("\n👋 Goodbye!")
            return False
    
    return True

def meal_planner_menu():
    """Interactive menu for meal planning"""
    print("\n" + "=" * 60)
    print("🍽️  AGENTIC MEAL PLANNER")
    print("=" * 60)
    
    try:
        num_people = int(input("Number of people: ").strip())
        num_days = int(input("Number of days to plan: ").strip())
        daily_calories = int(input("Daily calorie target per person: ").strip())
        budget = float(input("Budget in USD: ").strip())
        
        allergens_input = input("Allergens (comma-separated, e.g., dairy,nuts: ").strip()
        allergens = [a.strip() for a in allergens_input.split(",")] if allergens_input else []
        
        pantry_input = input("Pantry items (comma-separated, e.g., chicken,rice,broccoli: ").strip()
        pantry_items = [p.strip() for p in pantry_input.split(",")] if pantry_input else []
        
        print("\n" + "=" * 60)
        print("Building your meal plan...")
        print("=" * 60)
        
        meal_plan = build_meal_plan(
            num_people=num_people,
            num_days=num_days,
            daily_calories=daily_calories,
            allergens=allergens,
            budget=budget,
            pantry_items=pantry_items,
            max_refinements=3
        )
        
        grocery_list = generate_grocery_list(meal_plan, pantry_items)
        
        print("\n" + "=" * 60)
        print("🛒 YOUR GROCERY LIST")
        print("=" * 60)
        if grocery_list:
            for item in grocery_list:
                print(f"  • {item}")
        else:
            print("  ✓ You have all ingredients in your pantry!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n⚠️  Error: {e}")
    
    return True

def main():
    """Main program loop"""
    print("\n" + "=" * 60)
    print("🍎 FOOD & CALORIE MANAGEMENT SYSTEM")
    print("=" * 60)
    print("\nWelcome! You have two tools:")
    print("  1. 📊 Calorie Tracker - Log what you eat & calculate calories")
    print("  2. 🍽️  Meal Planner - Generate meal plans using your pantry")
    print()
    
    while True:
        print("-" * 60)
        print("MAIN MENU")
        print("-" * 60)
        print("  1. Use Calorie Tracker")
        print("  2. Use Meal Planner")
        print("  3. Exit")
        
        choice = input("\nChoose an option (1-3): ").strip()
        
        if choice == "1":
            if not calorie_tracker_menu():
                break
        
        elif choice == "2":
            if not meal_planner_menu():
                break
        
        elif choice == "3":
            print("\n👋 Goodbye! Stay healthy!")
            break
        
        else:
            print("⚠️  Invalid option. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()
