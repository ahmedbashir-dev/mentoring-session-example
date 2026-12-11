def test_valid_login(login_page):
    user_feed_page = login_page.login("johndoe@example.com", "admin123")
    assert user_feed_page.is_logged_in()