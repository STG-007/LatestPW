from pages.homepage import HomePage
def test_click(page):
    hp = HomePage(page)
    hp.goto()
    hp.go_to_menu('/view_cart')
    page.wait_for_timeout(2000)