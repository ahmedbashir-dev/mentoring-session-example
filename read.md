# POM
1. Design pattern for UI test automation
2. Each web page or its major component gets its own class
3. This class holds the page's locators and actions a user can perform there

```driver.find_element(By.XPATH, "//button[@class='btn btn-submit']")```