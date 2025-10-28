from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()
qn=int(input("Enter the leetcode Question Number:-->"))
language=input()
ques_name=f"give the question name only in one line for leetcode {qn}"
# ---------- GEMINI API (to get solution) ----------
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")
q_url=model.generate_content(ques_name).text.replace(" ","-").lower()
print(q_url)
prompt = f"Give me the {language} solution code only (no explanation) for leetcode {qn}.only code  do not change the class name and method name from the leetcode platform for that question  give solution accorsing to that. Note--'do not change the class name give with correct indendation make sure to give give code and do not change the class and method name.  ."

response = model.generate_content(prompt)
code_solution = response.text.replace("```","").replace(language,"").replace("python","")
print(code_solution)
print(q_url)

driver = webdriver.Chrome()
driver.get(f"https://leetcode.com/problems/{q_url}")
time.sleep(5)
driver.add_cookie({"name": "LEETCODE_SESSION", "value": os.getenv("LEETCODE_SESSION")})
driver.add_cookie({"name": "csrftoken", "value": os.getenv("csrftoken")})

driver.refresh()
time.sleep(5)
lang=driver.find_element(By.XPATH,'//*[@id="editor"]/div[1]/div[1]/div[1]/button/div')
lang.click()
time.sleep(3)

driver.find_element(By.XPATH,f"//div[contains(text(),'{language.capitalize()}')]").click()
time.sleep(5)
# Find editor (Monaco editor requires focusing first)
driver.execute_script("""
monaco.editor.getModels()[0].setValue(arguments[0]);
""", code_solution)
time.sleep(10)

submit_btn = driver.find_element(By.XPATH, "//span[normalize-space()='Submit']")
submit_btn.click()
time.sleep(30)
print("Code submitted successfully!")
