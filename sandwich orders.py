sandwich_orders = ['Pastrami Sandwich','Turkey Sandwich', 'Ham Sandwich', 'Tuna Sandwich',
                   'Pastrami Sandwich','Grilled Cheese', 'Pastrami Sandwich',
                   'Ice Cream Sandwich']
finished_sandwiches = []

while sandwich_orders:
    
    current_order = sandwich_orders.pop()
    if current_order != 'Pastrami Sandwich':
        print(f'Currently making {current_order}')
        finished_sandwiches.append(current_order)
    else:
        print("We cannot make Pastrami Sandwiches.")

print("A list of sandwiches made today: ")
for sandwiches in finished_sandwiches:
    print(sandwiches)