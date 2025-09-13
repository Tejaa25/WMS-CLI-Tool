class WarehouseError(Exception):
    pass

class LocationError(WarehouseError):
    pass

class InventoryError(WarehouseError):
    pass