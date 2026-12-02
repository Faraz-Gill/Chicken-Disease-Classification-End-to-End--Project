from cnnClassification import logger
from cnnClassification.pipeline.stage_01_ingestion import DataIngestionTrainingPipeline
from cnnClassification.pipeline.stage_02_prepare_base_model import PrepareBaseModelTrainingPipeline
from cnnClassification.pipeline.stage_03_prepare_callbacks import PrepareCalbacksTrainingPipeline


STAGE_NAME = "Data Ingestion Stage"
try:
    logger.info(f">>>>> STAGE {STAGE_NAME} started <<<<<")
    data_ingestion = DataIngestionTrainingPipeline()
    data_ingestion.main()
    logger.info(f">>>>> STAGE {STAGE_NAME} completed <<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise


STAGE_NAME = "Prepare Base Model"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started <<<<<\n\nx============x")
    obj = PrepareBaseModelTrainingPipeline()
    obj.main()
    logger.info(f">>>>> stage {STAGE_NAME} completed >>>>>\n\nx=============x")
except Exception as e:
    logger.exception(e)
    raise


STAGE_NAME = "Prepare Callbacks"
try:
    logger.info(f">>>>> stage {STAGE_NAME} started >>>>>\n\nx============x")
    obj = PrepareCalbacksTrainingPipeline()
    obj.main()
    logger.info(f">>>>> stage {STAGE_NAME} completed\n\nx===============x")
except Exception as e:
    logger.exception(e)
    raise