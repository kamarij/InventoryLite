
InventoryLite Test Cases
TC-01 Add Inventory Item
Input:

- Item Name: Laptop
- Quantity: 10
Expected Result:

- Item appears in inventory dashboard.
Actual Result:

- Pass


TC-02 Edit Inventory Item
Input:

- Laptop Quantity: 10 → 2
Expected Result:

- Updated quantity displayed.
Actual Result:

- Pass


TC-03 Low Stock Alert
Input:

- Quantity: 2
- Reorder Level: 5
Expected Result:

- Low Stock warning displayed.
Actual Result:

- Pass


TC-04 Delete Inventory Item
Input:

- Delete existing item
Expected Result:

- Item removed from dashboard.
Actual Result:

- Pass


TC-05 Negative Quantity Validation
Input:

- Quantity: -5
Expected Result:

- Validation error.
Actual Result:

- Pass
