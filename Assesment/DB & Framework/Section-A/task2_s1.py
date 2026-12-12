sales = {
    "Mumbai": {
        "Pizza": 50,
        "Burger": 30,
        "Pasta": 20
    },
    "Ahmedabad": {
        "Dhokla": 40,
        "Khaman": 25
    },
    "Mumbai Central": {
        "Sandwich": 15,
        "Pav Bhaji": 35
    }
}

dishes = [j for i in sales 
          if "Mumbai" in i 
          for j in sales[i]]

print(dishes)