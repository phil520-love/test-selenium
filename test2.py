from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
def sel():
    # 创建浏览器设置对象
    p1 = Options()
    # 禁用沙盒模式
    p1.add_argument('--no-sandbox')
    # 保持浏览器打开状态（默认是代码执行完成后自动关闭）
    p1.add_experimental_option('detach', True)

    # 指定 Chrome 浏览器的路径
    p1.binary_location = r'D:\Tools\Chrome\Application\chrome.exe'

    # 创建并启动浏览器
    a1 = webdriver.Chrome(service=Service('chromedriver.exe'), options=p1)

    return a1

a1=sel()
a1.implicitly_wait(10)
a1.maximize_window()
a1.get('https://www.bilibili.com/')
a1.find_element(By.CLASS_NAME,'nav-search-input').send_keys('巴旦木公主')
time.sleep(2)
a1.find_elements(By.TAG_NAME, 'svg')[3].click()

time.sleep(2)
target_svg = a1.find_elements(By.TAG_NAME, 'svg')[3]

# 打印该svg元素的标签名（通常是"svg"）
print("标签名:", target_svg.tag_name)

# 打印该元素的文本内容（如果有）
print("文本内容:", target_svg.text)

# 打印该元素的HTML源码（可以查看完整结构）
print("HTML源码:", target_svg.get_attribute('outerHTML'))

# 如果需要获取svg的特定属性（如width、height等）
print("宽度:", target_svg.get_attribute('width'))
print("高度:", target_svg.get_attribute('height'))
a2 = a1.window_handles
# print(a2)
a1.switch_to.window(a2[1])
time.sleep(5)
# a1.find_element(By.XPATH,'/html/body/div[3]/div/div[4]/div[2]/form/div[1]/input').click()
# a1.find_element(By.XPATH,'/html/body/div[3]/div/div[4]/div[2]/form/div[1]/input').send_keys('18890324826')
# time.sleep(1)
# a1.find_element(By.XPATH,'/html/body/div[3]/div/div[4]/div[2]/form/div[3]/input').click()
# a1.find_element(By.XPATH,'/html/body/div[3]/div/div[4]/div[2]/form/div[3]/input').send_keys('@ZYQzyq20021028')
# a1.find_element(By.XPATH,'/html/body/div[3]/div/div[4]/div[2]/div[2]/div[2]').click()
# a1.find_elements(By.TAG_NAME, 'li')[20].click()
a1.find_element(By.XPATH, '/html/body/div[3]/div/div[2]/div[1]/div[3]/div/div[1]/button').click()
time.sleep(1)
a1.find_element(By.XPATH,'/html/body/div[3]/div/div[2]/div[1]/div[3]/div/div[1]/div/button[2]').click()
time.sleep(2)
a1.find_element(By.XPATH, '/html/body/div[3]/div/div[2]/div[1]/div[3]/div/div[2]/div[2]/button[2]').click()
time.sleep(1)



a1.find_element(By.XPATH,
                '/html/body/div[3]/div/div[2]/div[2]/div/div/div[1]/div[3]/div/div[2]/a/div/div[1]/picture/img').click()

