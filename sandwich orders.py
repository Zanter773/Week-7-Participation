sandwich_orders = ['Turkey Sandwich', 'Ham Sandwich', 'Tuna Sandwich',
                   'Grilled Cheese', 'Ice Cream Sandwich']
finished_sandwiches = []

while sandwich_orders:
    current_order = sandwich_orders.pop()

    print(f'Currently making {current_order}')
    finished_sandwiches.append(current_order)

print("A list of sandwiches made today: ")
for sandwiches in finished_sandwiches:
    print(sandwiches)