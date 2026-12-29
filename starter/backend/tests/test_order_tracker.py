import pytest
from unittest.mock import Mock
from ..order_tracker import OrderTracker

# --- Fixtures for Unit Tests ---

@pytest.fixture
def mock_storage():
    """
    Provides a mock storage object for tests.
    This mock will be configured to simulate various storage behaviors.
    """
    mock = Mock()
    # By default, mock get_order to return None (no order found)
    mock.get_order.return_value = None
    # By default, mock get_all_orders to return an empty dict
    mock.get_all_orders.return_value = {}
    return mock

@pytest.fixture
def order_tracker(mock_storage):
    """
    Provides an OrderTracker instance initialized with the mock_storage.
    """
    return OrderTracker(mock_storage)


def test_add_order(order_tracker, mock_storage):
    order_tracker.add_order("Order1", "Laptop", 1, "CUST001")

    mock_storage.save_order.assert_called_once_with("Order1", {
        "order_id": "Order1",
        "item_name": "Laptop",
        "quantity": 1,
        "customer_id": "CUST001",
        "status": "pending",
    })

def test_add_order_fail_invalid_orderid(order_tracker, mock_storage):
    with pytest.raises(ValueError, match="order_id"):
        order_tracker.add_order("", "Laptop", 1, "CUST001")
    mock_storage.save_order.assert_not_called()

def test_add_order_fail_invalid_item(order_tracker, mock_storage):
    with pytest.raises(ValueError, match="item_name"):
        order_tracker.add_order("Order1", "", 1, "CUST001")
    mock_storage.save_order.assert_not_called()
    
    with pytest.raises(ValueError, match="quantity"):
        order_tracker.add_order("Order1", "Laptop", 0, "CUST001")
    mock_storage.save_order.assert_not_called()

    with pytest.raises(ValueError, match="customer_id"):
        order_tracker.add_order("Order1", "Laptop", 2, "")
    mock_storage.save_order.assert_not_called()

def test_get_order_by_id_returns_existing_order(order_tracker, mock_storage):
    mock_storage.get_order.return_value = {"order_id": "Order1", "item_name": "Laptop", "quantity": 1, "customer_id": "CUST001", "status": "pending"}
    order = order_tracker.get_order_by_id("Order1") 
    assert order["order_id"] == "Order1"

def test_get_order_by_blankid_returns_error(order_tracker, mock_storage):
    with pytest.raises(ValueError, match="order_id"):
        order_tracker.get_order_by_id("") 
    mock_storage.get_order.assert_not_called()



def test_update_order_status(order_tracker, mock_storage):
    #give update_order_status a mock order to update
    mock_storage.get_order.return_value = {"order_id": "Order1", "item_name": "Laptop", "quantity": 1, "customer_id": "CUST001", "status": "pending"}

    #now update it
    result = order_tracker.update_order_status("Order1", "shipped")

    #now check if save_order was called with the updated order
    assert result == {"order_id": "Order1", "item_name": "Laptop", "quantity": 1, "customer_id": "CUST001", "status": "shipped"}
    mock_storage.save_order.assert_called_once_with("Order1", result)

def test_update_order_status_missing_order(order_tracker, mock_storage):
    #give update_order_status a mock order to update
    mock_storage.get_order.return_value = None

    #now update it
    with pytest.raises(ValueError, match="Order with ID 'Order2' does not exist"):
        order_tracker.update_order_status("Order2", "shipped")
    mock_storage.get_order.assert_called_once_with("Order2")


def test_list_all_orders_returns_all_orders(order_tracker, mock_storage):

    #Give the internal call to storage "get_all_orders" a mock return value with 2 entires
    mock_storage.get_all_orders.return_value = {"Order1": {"order_id": "Order1", "item_name": "Laptop", "quantity": 1, "customer_id": "CUST001", "status": "pending"},
                                                 "Order2": {"order_id": "Order2", "item_name": "Monitor", "quantity": 2, "customer_id": "CUST001", "status": "pending"}
                                                 }
    #now call order trecker.list_all_orders()
    orders = order_tracker.list_all_orders()
    #check if we got those 2 orders back
    assert len(orders) == 2
    assert orders[0]["order_id"] == "Order1"
    assert orders[1]["order_id"] == "Order2"

def test_list_all_orders_returns_all_orders_by_status(order_tracker, mock_storage):

    #Give the internal call to storage "get_all_orders" a mock return value with 2 entires
    mock_storage.get_all_orders.return_value = {"Order1": {"order_id": "Order1", "item_name": "Laptop", "quantity": 1, "customer_id": "CUST001", "status": "pending"},
                                                 "Order2": {"order_id": "Order2", "item_name": "Monitor", "quantity": 2, "customer_id": "CUST001", "status": "shipped"}
                                                 }
                                                 
    #now call order trecker.list_all_orders()
    orders = order_tracker.list_orders_by_status("shipped")
    #check if we got those 1 order back
    assert len(orders) == 1
    assert orders[0]["order_id"] == "Order2"
