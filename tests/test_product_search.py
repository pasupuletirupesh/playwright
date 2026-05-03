from playwright.sync_api import expect
from pages.home_page import HomePage

def test_product_search(page):
    """
    Automated Test Case: Verify that a user can search for a product and view results.
    """

    # --- Step 1: Create Page Object Instances ---
    home_page = HomePage(page)

    # --- Step 2: Search for a Product ---
    search_query = "Laptop"
    home_page.set_search_query(search_query)
    home_page.click_search()

    # --- Step 3: Verify Search Results ---
    search_results = home_page.get_search_results()
    expect(search_results).to_have_count_greater_than(0)  # Expect at least one result