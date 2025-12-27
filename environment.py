from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
from behavex_images import image_attachments
from behavex_images.image_attachments import AttachmentsCondition
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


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

def after_step(context, step):
    # Capturar tanto fallos como errores (behave puede marcar como 'error')
    if step.status in ('failed', 'error'):
        driver = getattr(context, 'driver', None)
        logger.info(f"after_step triggered for status={step.status}")
        if driver:
            try:
                logger.info("Intentando adjuntar captura desde after_step...")
                image_attachments.attach_image_binary(context, driver.get_screenshot_as_png())
                logger.info("Captura adjuntada correctamente en after_step.")
            except Exception as ex:
                logger.exception(f"Error al adjuntar captura en after_step: {ex}")
        else:
            logger.warning(f"No hay `driver` disponible en after_step para tomar captura (status={step.status}).")

def after_scenario(context, scenario):
    logger.info(f"Finalizando escenario: {scenario.name}")
    driver = getattr(context, 'driver', None)
    if driver:
        try:
            if scenario.status in ('failed', 'error'):
                logger.info(f"after_scenario triggered for status={scenario.status}; intentando adjuntar captura...")
                # adjuntamos captura en el nivel escenario (útil si falla en setup)
                try:
                    image_attachments.attach_image_binary(context, driver.get_screenshot_as_png())
                    logger.info("Captura adjuntada correctamente en after_scenario.")
                except Exception as ex:
                    logger.exception(f"Error al adjuntar captura en after_scenario: {ex}")

                # obtener logs del navegador si están disponibles
                try:
                    logs = driver.get_log('browser') if 'goog:loggingPrefs' in driver.capabilities else []
                    for entry in logs:
                        logger.error(f"Log entry: {entry}")
                except Exception as log_error:
                    logger.error(f"Error al obtener logs del navegador: {log_error}")

            driver.quit()
        except Exception as e:
            logger.exception(f"Error al cerrar el navegador: {e}")
        finally:
            context.driver = None
    else:
        logger.info("No hay `driver` para cerrar en after_scenario.")