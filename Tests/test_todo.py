from pages.TodoPage import TodoPage
from playwright.sync_api import expect
from utils.logger import logger
def test_trial(page):
    tp = TodoPage(page)
    logger.info('Navigating to the page')
    tp.goto()
    logger.info('Adding a task')
    tp.add_task('Learn Automation')
    logger.info('Adding a task')
    tp.add_task('Learn POM')
    logger.info('Adding a complete task')
    tp.complete_task('Learn POM')

def test_todoo(page):
    tp = TodoPage(page)
    tp.goto()
    tp.add_task('Learn Automation')
    tp.verify_task('Learn Automation')
    tp.delete_task('Learn POM')
    page.wait_for_timeout(4000)




