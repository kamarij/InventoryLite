sig InventoryItem {
    quantity: Int,
    reorderLevel: Int
}

fact NonNegativeQuantity {
    all i: InventoryItem | i.quantity >= 0
}

fact NonNegativeReorderLevel {
    all i: InventoryItem | i.reorderLevel >= 0
}

pred LowStock[i: InventoryItem] {
    i.quantity <= i.reorderLevel
}