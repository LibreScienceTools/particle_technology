import logging
from sklearn.metrics import r2_score


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)
def r2_test(y_true, y_predict, r2_threshold=0.95):

    '''This function calculates the R² value between two datasets and returns true if R² is greater than the threshold (default R_thres=0.95). Otherwise, it returns false.'''
    
    R2_score = r2_score(y_true, y_predict)
    if(R2_score < 0.95):
        logger.error(f"R2 value between data set and equation is {R2_score} less than 0.95. Check implementation!")
        return False
    else:
        logger.info(f"R2 value between data set and equation is {R2_score} greater than 0.95. Test successful!")
        return True