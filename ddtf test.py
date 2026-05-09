#importing functions from selenium and openpyxl. also import LoginPage class from pages.py
import pytest
import os
from selenium import webdriver
from datetime import datetime
from openpyxl import load_workbook
from pages import LoginPage

#finding path of data.xlsx
BASE_DIR = os.path.dirname(__file__)
EXCEL_FILE = os.path.join(BASE_DIR, "data.xlsx")

#storing webpage url in URL
URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

#fixtures to call functions in pages and driver to open browser
@pytest.fixture(scope="function")
def driver():
    driver =webdriver.Chrome()
    driver.maximize_window()
    yield driver

#Loading workbook and getting columns in excel file
def get_excel_data():
    workbook = load_workbook(EXCEL_FILE)
    sheet = workbook.active
    data = []
    for row in sheet.iter_rows(min_row = 2, values_only=True):
        test_id, username, password, date, time, tester, result = row
        data.append((test_id,username,password))
    return data

#passing parametrize from excel to login page
@pytest.mark.parametrize("test_id, username, password",get_excel_data())
def test_login(driver, test_id, username, password):
    workbook = load_workbook(EXCEL_FILE)
    sheet = workbook.active

    page = LoginPage(driver)
    page.load(URL)
    page.login(username,password)

    #Capture date and time
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H: %M: %S")

    #Find the correct row in excel
    for row in range(2, sheet.max_row + 1):
        if sheet.cell(row, 1).value==test_id:
            sheet.cell(row, 4).value=date_str
            sheet.cell(row,5).value=time_str

            if page.is_login_successful():
                sheet.cell(row,7).value="Passed"
            else:
                sheet.cell(row, 7).value="Failed"
            break
    workbook.save(EXCEL_FILE)
    driver.quit()