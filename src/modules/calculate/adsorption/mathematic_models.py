import sympy as sp

def elovich_model(a:float, b: float, t:int ):
    f = 1 / b * sp.log(1 + a*b*t)
    return f

def regression_non_linear_levenberg_marquardt(function): 
    pass 

if __name__ == "__main__":

    regression_non_linear_levenberg_marquardt(elovich_model)
    
