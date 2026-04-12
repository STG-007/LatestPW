from playwright.sync_api import expect
class TodoPage:
    def __init__(self,page):
        self.page = page
        self.task_input =  page.get_by_placeholder("What needs to be done?")
    
    def goto(self):
        self.page.goto('https://demo.playwright.dev/todomvc')
    
    def add_task(self,task):
        self.task_input.fill(task)
        self.page.keyboard.press('Enter')
    
    def get_task_locator(self,task):
        return self.page.locator('li').filter(has_text = task)

    def verify_task(self,taskname):
        expect(self.get_task_locator(taskname)).to_be_visible()

    def delete_task(self,taskname):
        self.get_task_locator(taskname).hover()
        self.page.locator('//button[@class="destroy"]').click()
    
    def complete_task(self, task_name):
        self.get_task_locator(task_name).get_by_role('checkbox').click()
 