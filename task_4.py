new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

#Перенос task_005 из списка new_tasks в список completed_tasks
completed_tasks.append(new_tasks.pop(4))

#Удаление task_007 из списка new_tasks
new_tasks.remove('task_007')

#Вывод на экран последней задачи из списка new_tasks
print(new_tasks[-1])
