temp= eval(input('Enter a temperature in Celsius:'))
print('In farenheit,that is', 9/5*temp + 32)
temp= eval(input('Enter a temperature in Celsius:'))
f_temp = 9/5*temp +32
print('In farenheit,that is',f_temp)
if f_temp>212:
    print('That temperature is above the boiling point.')
    if f_temp<32:
        print('That Temperature is below the freezing point.')
