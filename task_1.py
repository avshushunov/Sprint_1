text = '1h 45m,360s,25m,30m 120s,2h 60s'

i = text.replace(',',' ').split(' ')
minute = 0

for time in i:
    if 'h' in time:
        minute += int(time.replace('h','')) * 60
    if 's' in time:
        minute += int(time.replace('s','')) / 60
    if 'm' in time:
        minute += int(time.replace('m',''))

print('Результат:', minute, 'минут')

# Оператор "/" использовал специально, т.к. результат в минутах может быть дробным
# Если бы в условиях требовался целочисленный результат, я бы использовал "//"
# :)
