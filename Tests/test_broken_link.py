import pytest
from utilities.link_checker import check_all_links

@pytest.mark.smoke
def test_validate_all_links(driver, login_user):
    driver = login_user("standard_user", "secret_sauce")
    valid, broken = check_all_links(driver)
    # Test should fail if any broken links exist
    assert broken == 0, f"{broken} broken links found!"

