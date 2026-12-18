tasks = []
while True:
  print("==|==|=UBAID'S TO DO LIST=|==|==")
  print("1. add taks")
  print("2. mark task")
  print("3. unmarked task")
  print("4. remove task")
  print("5. show task")
  print("6. exit")
  try:
    choice = int(input("enter a choice"))
  except ValueError:
    print("enter a number")
    continue
  if choice == 1:
    add = input("enter task to add").lower()
    found = False
    for task in tasks:
      if task.lstrip("✅") == add:
        found = True
        break
    if found:
      print("task already exist")
    else:
      tasks.append(add)
      print("task add successful")
  elif choice == 2:
    mark = input("enter task to mark").lower()
    found = False
    for i in range(len(tasks)):
      if tasks[i].lstrip("✅") == mark:
        found = True
        break
    if found:
      if tasks[i].startswith("✅"):
        print("task already mark")
      else:
        tasks[i] = "✅" + tasks[i]
        print("tasks mark successful")
    if not found:
      print("task not found")
  elif choice == 3:
    unmark = input("enter task to unmark").lower()
    found = False
    for un in range(len(tasks)):
      if tasks[un].lstrip("✅") == unmark:
        found = True
        break
    if found:
      if tasks[un].startswith("✅"):
        tasks[un] = tasks[un].lstrip("✅")
        print("task unmark successful")
      else:
        print("task already unmark")
    if not found:
      print("task not found")
  elif choice == 4:
    rmv = input("enter task to remove").lower()
    found = False
    for r in range(len(tasks)):
      if tasks[r].lstrip("✅") == rmv:
        found = True
        break
    if found:
      tasks.pop(r)
      print("task remove successful")
    if not found:
      print("task not found")
  elif choice == 5:
    if not tasks:
      print("tasks empty")
    else:
      print("==|==|=YOUR TASKS=|==|==")
      for i, task in enumerate(tasks, start=1):
        print(i, task)
  elif choice == 6:
    print("goodbye")
    break
  else:
    print("invalid choice")
    
        
        
      
          
          
  