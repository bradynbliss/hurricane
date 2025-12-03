def linear(m,x,b):
    y = m*x + b
    return y
def slope_units(x_units,y_units):
    x_units = x_units.rstrip('s')
    y_units = y_units.rstrip('s')                          
    return y_units + '/' + x_units
def print_equation(m,b,x_units,y_units):
    print('The equation of the line is: y = ' + str(m) + ' ' + slope_units(x_units,y_units) + ' x + ' + str(b) + ' ' + y_units)
def mB_to_Pa(mB):
    return mB * 100
def kt_to_metric(kt):
    return kt/1.944

