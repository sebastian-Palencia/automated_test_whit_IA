
from requests import options
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
from behavex_images import image_attachments
import logging
from src.utils.ai_assistant import AIAssistant
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from appium import webdriver as mobile_driver
from appium.options.android import UiAutomator2Options
from src.pages.mobile.login_page import MobileLoginPage
from dotenv import load_dotenv
load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
ai_handler = AIAssistant()

def before_scenario(context, scenario):
    
    es_mobile =  "mobile" in scenario.filename
    if es_mobile:
        logger.info("Appium - Config mobile device")
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.set_capability("appium:udid", "bd82a60a")
        
        apk_path = os.path.abspath("resource/apps/mda-2.2.0-25.apk")
        options.app = apk_path
        options.set_capability("appium:appWaitActivity", "*")
        options.set_capability("appium:appWaitDuration", 20000)
        
        options.set_capability("appium:ignoreHiddenApiPolicyError", True)
        options.set_capability("appium:noReset", False)
        
        context.driver = mobile_driver.Remote("http://127.0.0.1:4723", options=options)
        context.platform = "mobile"
        context.driver.implicitly_wait(10)

        context.login_page = MobileLoginPage(context.driver)
    else:
        execution_mode = os.environ.get('execution_mode', 
                         context.config.userdata.get('execution_mode', 'local'))

        headless = os.environ.get('HEADLESS', 
                   str(context.config.userdata.getbool('headless', False))).lower() == 'true'

        chrome_options = Options()
        if headless or execution_mode == 'remote':
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--window-size=1920,1080")

        if execution_mode == 'remote':
            hub_url = os.environ.get('SELENIUM_GRID_URL', "http://selenium-hub:4444/wd/hub")        
            context.driver = webdriver.Remote(
                command_executor=hub_url,
                options=chrome_options
            )
        else:
            service = ChromeService(ChromeDriverManager().install())
            context.driver = webdriver.Chrome(service=service, options=chrome_options)

        context.driver.implicitly_wait(10)

def after_step(context, step):
    if step.status in ('failed', 'error'):
        driver = getattr(context, 'driver', None)
        logger.info(f"after_step triggered for status={step.status}")
        
        if driver:
            try:
                screenshot_bytes = driver.get_screenshot_as_png()
                image_attachments.attach_image_binary(context, screenshot_bytes)
                logger.info("Capture of screenshot completed.")
                try:
                    logger.info("Starting AI analysis of the failure...")
                    clean_step_name = step.name.replace(' ', '_').replace('"', '').replace(':', '')[:30]
                    temp_path = f"output/step_error_{clean_step_name}.png"
                    with open(temp_path, 'wb') as f:
                        f.write(screenshot_bytes)

                    error_msg = str(getattr(step, 'exception', step.error_message))
                    diagnosis = ai_handler.analize_failure(step.name, error_msg, temp_path)
                    if diagnosis:
                        logger.info(f"\n AI analysis:\n{diagnosis}\n")
                    # Clean up temporary file
                    if os.path.exists(temp_path):
                        os.remove(temp_path)

                except Exception as ai_ex:
                    logger.error(f"The IA failed to analyze the failure: {ai_ex}")

            except Exception as ex:
                logger.exception(f"Critic error: {ex}")
        else:
            logger.warning(f"Not driver available in after_step.")

def after_scenario(context, scenario):
    driver = getattr(context, 'driver', None)
    if driver:
        try:
            if scenario.status in ('failed', 'error'):
               try:
                   image_attachments.attach_image_binary(context, driver.get_screenshot_as_png())
               except Exception:
                   pass
               try:
                   if getattr(context, 'platform', 'web') == 'web':
                       logs = driver.get_log('browser') if 'goog:loggingPrefs' in driver.capabilities else []
                       for entry in logs:
                           logger.info(f"Browser log: {entry}")
               except Exception as log_error:
                   logger.error(f"Error obtaining logs: {log_error}")
            driver.quit()
        except Exception as e:
            logger.exception(f"Error to close the browser: {e}")
        finally:
            context.driver = None
    else:
        logger.info("Not driver to close in after_scenario.")