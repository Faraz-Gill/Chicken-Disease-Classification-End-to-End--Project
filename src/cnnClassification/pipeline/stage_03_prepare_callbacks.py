from cnnClassification.config.configuration import ConfigurationManager
from cnnClassification.components.prepare_callbacks import PrepareCallback
from cnnClassification import logger


STAGE_NAME = "Prepare Calbacks"

class PrepareCalbacksTrainingPipeline:
    def __init__(self):
        pass


    def main(self):
        config = ConfigurationManager()
        prepare_callback_config = config.get_prepare_callback_config()
        prepare_callbacks = PrepareCallback(config=prepare_callback_config)
        callback_list = prepare_callbacks.get_tb_ckpt_callbacks()


if __name__ == "__main__":
    try:
        logger.info(f">>>>> stage {STAGE_NAME} started >>>>>\n\nx============x")
        obj = PrepareCalbacksTrainingPipeline()
        obj.main()
        logger.info(f">>>>> stage {STAGE_NAME} completed\n\nx===============x")
    except Exception as e:
        logger.exception(e)
        raise
