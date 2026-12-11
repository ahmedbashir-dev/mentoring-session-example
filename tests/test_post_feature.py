post_caption = "Yet another autmated post with caption only"


def test_caption_only_post(login_page):
    feed_page = login_page.login("johndoe@example.com", "admin123")
    feed_page.open_post_modal()
    assert feed_page.is_post_modal_open()
    feed_page.create_post(post_caption)
    feed_page.wait_until_closed()
    assert feed_page.get_latest_added_post_text(post_caption)
