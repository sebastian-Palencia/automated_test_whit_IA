from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
from behavex_images import image_attachments
from behavex_images.image_attachments import AttachmentsCondition




def before_scenario(context, scenario):
    # 1. Prioridad: Variables de Entorno (Docker), luego behave.ini (context.config), luego default 'local'
    execution_mode = os.environ.get('execution_mode', 
                     context.config.userdata.get('execution_mode', 'local'))
    
    headless = os.environ.get('HEADLESS', 
               str(context.config.userdata.getbool('headless', False))).lower() == 'true'

    # 2. Configuración de Chrome Options
    chrome_options = Options()
    if headless or execution_mode == 'remote':
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

    # 3. Inicialización del Driver
    if execution_mode == 'remote':
        # Buscamos la URL del Grid que definimos en el Compose
        hub_url = os.environ.get('SELENIUM_GRID_URL', "http://selenium-hub:4444/wd/hub")
        print(f"DEBUG: Conectando a Selenium Grid en {hub_url}...")
        
        context.driver = webdriver.Remote(
            command_executor=hub_url,
            options=chrome_options
        )
    else:
        # Local
        from selenium.webdriver.chrome.service import Service as ChromeService
        from webdriver_manager.chrome import ChromeDriverManager
        
        print("DEBUG: Iniciando Chrome Local...")
        service = ChromeService(ChromeDriverManager().install())
        context.driver = webdriver.Chrome(service=service, options=chrome_options)

    context.driver.implicitly_wait(10)

def after_scenario(context, scenario):
    if hasattr(context, 'driver'):
        context.driver.quit()

def after_step(context, step):
    if step.status == 'failed':
        try:
            image_attachments.attach_image_binary(context, context.driver.get_screenshot_as_png())
        except Exception as ex:
            logger.error(f"Error al adjuntar captura en after_step: {ex}")