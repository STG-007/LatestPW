class HomePage:
    def __init__(self,page):
        self.page = page 
        self.ProductLink = page.locator("//a[@href='/products']")
        self.CartLink = page.locator("//a[@href='/view_cart']")
    
    def go_to_menu(self,name):
        return self.page.locator(f"//a[@href='{name}']")
    
    def goto(self):
        self.page.goto('https://automationexercise.com/')

