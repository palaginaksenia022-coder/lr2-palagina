# # #Контейнер расчета
# # from sympy import *

# # k, T, C, L = symbols('k C T L')
# # #1 - Линейный
# # C_ost = 100000
# # Am_lst = []
# # C_ost_lst = []
# # for i in range(5):
# #   Am = (C - L) / T
# #   C_ost -= Am.subs({C: 100000, T: 5, L: 0})
# #   Am_lst.append(round(Am.subs({C: 100000, T: 5, L: 0}), 2))
# #   C_ost_lst.append(round(C_ost, 2))
# # print('Am_lst:', Am_lst)
# # print('C_ost_lst:', C_ost_lst)
# # #2 -Способ
# # Aj = 0
# # C_ost = 100000
# # Am_lst_2 = []
# # C_ost_lst_2 = []
# # for i in range(5):
# #   Am = k * 1 / T * (C - Aj)
# #   C_ost -= Am.subs({C: 100000, T: 5, k: 2})
# #   Am_lst_2.append(round(Am.subs({C: 100000, T: 5, k: 2}), 2))
# #   Aj += Am
# #   C_ost_lst_2.append(round(C_ost, 2))
# # print('Am_lst_2:', Am_lst_2)
# # print('C_ost_lst_2:', C_ost_lst_2)

# # #3 Задача
# # #1 способ
# # C_ost = 30000
# # Am_lst = []
# # C_ost_lst = []
# # for i in range(8):
# #   Am = (C - L) / T
# #   C_ost -= Am.subs({C: 30000, T: 8, L: 0})
# #   Am_lst.append(round(Am.subs({C: 30000, T: 8, L: 0}), 2))
# #   C_ost_lst.append(round(C_ost, 2))
# # print('Am_lst:', Am_lst)
# # print('C_ost_lst:', C_ost_lst)
# # #2 -Способ
# # Aj = 0
# # C_ost = 30000
# # Am_lst_2 = []
# # C_ost_lst_2 = []
# # for i in range(8):
# #   Am = k * 1 / T * (C - Aj)
# #   C_ost -= Am.subs({C: 30000, T: 8, k: 2})
# #   Am_lst_2.append(round(Am.subs({C: 30000, T: 8, k: 2}), 2))
# #   Aj += Am
# #   C_ost_lst_2.append(round(C_ost, 2))
# # print('Am_lst_2:', Am_lst_2)
# # print('C_ost_lst_2:', C_ost_lst_2)

# # #Табличный ввод

# # import pandas as pd

# # Y = range(1, 9)
# # table1 = list(zip(Y, C_ost_lst, Am_lst))
# # table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# # tfame = pd.DataFrame(table1, columns=['Y', 'C_ost_lst', 'Am_lst'])
# # tfame2 = pd.DataFrame(table2, columns=['Y', 'C_ost_lst_2', 'Am_lst_2'])
# # print(tfame)
# # print(tfame2)

# # #Контейнер визуализации
# # import numpy as np
# # import matplotlib.pyplot as plt

# # plt.plot(tfame['Y'], tfame['C_ost_lst'], label='Am')
# # plt.savefig('chart1.png')
# # plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label='Am_2')
# # plt.savefig('chart2.png')

# # vals = Am_lst
# # labels = [str(x) for x in range(1, 9)]
# # explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# # fig, ax = plt.subplots()
# # ax.pie(vals,
# #        labels=labels,
# #        autopct='%1.1f%%',
# #        shadow=True,
# #        explode=explode,
# #        wedgeprops={
# #            'lw': 1,
# #            'ls': '--',
# #            'edgecolor': "k"
# #        },
# #        rotatelabels=True)
# # ax.axis("equal")
# # plt.savefig('chart3.png')

# # vals = Am_lst_2
# # labels = [str(x) for x in range(1, 9)]
# # explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# # fig, ax = plt.subplots()
# # ax.pie(vals,
# #        labels=labels,
# #        autopct='%1.1f%%',
# #        shadow=True,
# #        explode=explode,
# #        wedgeprops={
# #            'lw': 1,
# #            'ls': '--',
# #            'edgecolor': "k"
# #        },
# #        rotatelabels=True)
# # ax.axis("equal")
# # plt.savefig('chart4.png')

# # plt.clf()
# # table1 = list(zip(Y, Am_lst))
# # table2 = list(zip(Y, Am_lst_2))
# # tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
# # tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
# # plt.bar(tfame['Y'], tfame['Am_lst'])
# # plt.savefig('chart5.jpeg')

# # plt.clf()
# # table1 = list(zip(Y, Am_lst))
# # table2 = list(zip(Y, Am_lst_2))
# # tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
# # tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
# # plt.bar(tfame['Y'], tfame['Am_lst'])
# # plt.savefig('chart5.jpeg')
# # plt.figure()
# # plt.bar(tfame2['Y'], tfame2['Am_lst_2'])
# # plt.savefig('chart6.png')



# #Общее задание. ЛР 3
# import os
# S1_palagina=os.environ['S1_palagina']
# print(S1_palagina)

# import os
# S2_palagina=os.environ['S2_palagina']
# print(S2_palagina)

# import os
# S3_palagina=os.environ['S3_palagina']
# print(S3_palagina)


# #Индивидуальное задание.Вариант - 2

# #Контейнер расчета
# from sympy import *

# k, T, C, L = symbols('k C T L')
# #1 - Линейный
# C_ost = 50000
# Am_lst = []
# C_ost_lst = []
# for i in range(9):
#   Am = (C - L) / T
#   C_ost -= Am.subs({C: 50000, T: 9, L: 0})
#   Am_lst.append(round(Am.subs({C: 50000, T: 9, L: 0}), 2))
#   C_ost_lst.append(round(C_ost, 2))
# print('Am_lst:', Am_lst)
# print('C_ost_lst:', C_ost_lst)
# #2 -Способ
# Aj = 0
# C_ost = 50000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(9):
#   Am = k * 1 / T * (C - Aj)
#   C_ost -= Am.subs({C: 50000, T: 9, k: 2})
#   Am_lst_2.append(round(Am.subs({C: 50000, T: 9, k: 2}), 2))
#   Aj += Am
#   C_ost_lst_2.append(round(C_ost, 2))
# print('Am_lst_2:', Am_lst_2)
# print('C_ost_lst_2:', C_ost_lst_2)

# #Табличный ввод

# import pandas as pd

# Y = range(1, 10)
# table1 = list(zip(Y, C_ost_lst, Am_lst))
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=['Y', 'C_ost_lst', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns=['Y', 'C_ost_lst_2', 'Am_lst_2'])
# print(tfame)
# print(tfame2)

# #Контейнер визуализации
# import numpy as np
# import matplotlib.pyplot as plt

# plt.plot(tfame['Y'], tfame['C_ost_lst'], label='Am')
# plt.savefig('scheme1.png')
# plt.plot(tfame2['Y'], tfame2['C_ost_lst_2'], label='Am_2')
# plt.savefig('scheme2.png')

# vals = Am_lst
# labels = [str(x) for x in range(1, 10)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(vals,
#        labels=labels,
#        autopct='%1.1f%%',
#        shadow=True,
#        explode=explode,
#        wedgeprops={
#            'lw': 1,
#            'ls': '--',
#            'edgecolor': "k"
#        },
#        rotatelabels=True)
# ax.axis("equal")
# plt.savefig('scheme3.png')

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 10)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(vals,
#        labels=labels,
#        autopct='%1.1f%%',
#        shadow=True,
#        explode=explode,
#        wedgeprops={
#            'lw': 1,
#            'ls': '--',
#            'edgecolor': "k"
#        },
#        rotatelabels=True)
# ax.axis("equal")
# plt.savefig('scheme4.png')

# plt.clf()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
# plt.bar(tfame['Y'], tfame['Am_lst'])
# plt.savefig('scheme5.jpeg')

# plt.clf()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
# tfame2 = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
# plt.bar(tfame['Y'], tfame['Am_lst'])
# plt.savefig('scheme5.jpeg')
# plt.figure()
# plt.bar(tfame2['Y'], tfame2['Am_lst_2'])
# plt.savefig('scheme6.png')

#Индивидуальное задание. ЛР 3.
#Контейнер безопасности гипервизора

import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
# 1 пункт, создание ключей
S1 = os.environ.get('HYPERVISOR_API_KEY', 'sk_hv_8f3a9c2e')
S2 = os.environ.get('VM_MONITOR_TOKEN', 'sk_vm_5f7e1a9c')
S3 = os.environ.get('LOG_SIGN_KEY', 'sk_log_9d2c1b7a')

print("СЕКРЕТНЫЕ КЛЮЧИ:")
print(f"HYPERVISOR_API_KEY: {S1}")
print(f"VM_MONITOR_TOKEN: {S2}")
print(f"LOG_SIGN_KEY: {S3}")

#опасные системные вызовы (словарь атак)
dangerous_syscalls ={
  "ptrace": 40,
  "execve": 35,
  "mmap": 25,
  "mprotect": 30,
  "kexec_load": 50,
}
allow_threshold = 30
limit_threshhold = 60
SUSPICIOUS_HOURS = {2, 3, 4, 5}
TRUSTED_IPS = {"10.10.10.1", "10.10.10.2", "192.168.1.5"}

#Контейнер расчета
print ("\nЗАПУСК МОНИТОРИНГА СИСТЕМНЫХ ВЫЗОВОВ:")

# 3. Входные данные (системные вызовы от ВМ к гипервизору)
syscalls_data = [
    {"vm_id": "vm-payment-01", "syscall": "read", "user": "payment_system", "ip": "10.10.10.50", "hour": 14, "auth_ok": True},
    {"vm_id": "vm-payment-01", "syscall": "write", "user": "payment_system", "ip": "10.10.10.50", "hour": 14, "auth_ok": True},
    {"vm_id": "vm-db-01", "syscall": "read", "user": "db_user", "ip": "10.10.10.60", "hour": 11, "auth_ok": True},
    {"vm_id": "vm-attacker", "syscall": "ptrace", "user": "unknown", "ip": "172.16.9.13", "hour": 3, "auth_ok": True},
    {"vm_id": "vm-attacker", "syscall": "execve", "user": "unknown", "ip": "172.16.9.13", "hour": 3, "auth_ok": False},
    {"vm_id": "vm-payment-01", "syscall": "mmap", "user": "payment_system", "ip": "10.10.10.50", "hour": 2, "auth_ok": True},
    {"vm_id": "vm-db-01", "syscall": "kexec_load", "user": "db_user", "ip": "10.10.10.60", "hour": 4, "auth_ok": True},
    {"vm_id": "vm-new-02", "syscall": "ptrace", "user": "attacker2", "ip": "10.20.30.40", "hour": 1, "auth_ok": False},
    {"vm_id": "vm-payment-01", "syscall": "mprotect", "user": "payment_system", "ip": "10.10.10.50", "hour": 3, "auth_ok": False},
]

risk_scores = []
decisions = []
vm_ids = []
syscall_names = []
users = []
ips = []
hours = []

for syscall in syscalls_data:
  risk = 0

  if syscall["syscall"] in dangerous_syscalls:
      risk += dangerous_syscalls [syscall["syscall"]]
  if not syscall["auth_ok"]:
      risk += 35
  if syscall["hour"] in SUSPICIOUS_HOURS:
      risk += 15
  if syscall["ip"] not in TRUSTED_IPS:
      risk += 10

  if risk >= limit_threshhold:
      decision = "BLOCK"
  elif risk >= allow_threshold:
      decision = "LIMIT"
  else:
      decision = "ALLOW"

  risk_scores. append(risk)
  decisions.append(decision)
  vm_ids.append(syscall["vm_id"])  
  syscall_names.append(syscall["syscall"])
  users.append(syscall["user"])
  ips.append(syscall["ip"])
  hours.append(syscall["hour"])  
  print(f"[{datetime.now().strftime('%H:%M:%S')}] {syscall['vm_id']} | {syscall['syscall']} | риск={risk} | решение={decision}")
  if decision == "BLOCK":
      print(f"   ИЗОЛЯЦИЯ: ВМ {syscall['vm_id']} изолирована от гипервизора")

# 5. Табличное представление результатов
df = pd.DataFrame({
    'VM_ID': vm_ids,
    'Syscall': syscall_names,
    'User': users,
    'IP': ips,
    'Hour': hours,
    'Risk': risk_scores,
    'Decision': decisions
})
print("\nТАБЛИЦА РЕЗУЛЬТАТОВ:")
print(df.to_string(index=False))

df.to_csv('hypervisor_monitor_results.csv', index=False, encoding='utf-8-sig')
print("\nСохранено: hypervisor_monitor_results.csv")

# График 1: Уровень риска по ВМ
vm_risk = df.groupby('VM_ID')['Risk'].sum()
colors = ['red' if x >= 60 else 'orange' if x >= 30 else 'green' for x in vm_risk]
plt.figure(figsize=(10, 6))
plt.bar(vm_risk.index, vm_risk.values, color=colors)
plt.axhline(y=60, color='red', linestyle='--', label='Блокировка (60)')
plt.axhline(y=30, color='orange', linestyle='--', label='Предупреждение (30)')
plt.title('Уровень риска по виртуальным машинам')
plt.xlabel('Виртуальная машина')
plt.ylabel('Суммарный риск')
plt.legend()
plt.tight_layout()
plt.savefig('risk_by_vm.png')
plt.close()
print("Сохранен: risk_by_vm.png")


# График 2: Распределение решений
decision_counts = df['Decision'].value_counts()
colors_pie = ['red' if d == 'BLOCK' else 'orange' if d == 'LIMIT' else 'green' for d in decision_counts.index]
plt.figure(figsize=(8, 8))
plt.pie(decision_counts.values, labels=decision_counts.index, autopct='%1.1f%%', colors=colors_pie, shadow=True)
plt.title('Распределение решений контейнера безопасности')
plt.tight_layout()
plt.savefig('decision_pie.png')
plt.close()
print("Сохранен: decision_pie.png")

# График 3: Опасные системные вызовы
dangerous_df = df[df['Syscall'].isin(dangerous_syscalls.keys())]
if not dangerous_df.empty:
    syscall_counts = dangerous_df['Syscall'].value_counts()
    plt.figure(figsize=(10, 6))
    plt.bar(syscall_counts.index, syscall_counts.values, color='red')
    plt.title('Обнаруженные опасные системные вызовы')
    plt.xlabel('Системный вызов')
    plt.ylabel('Количество')
    plt.tight_layout()
    plt.savefig('dangerous_syscalls.png')
    plt.close()
    print("Сохранен: dangerous_syscalls.png")
else:
    print("Опасные вызовы не обнаружены")


# 7. Итоговый отчет
print("\nИТОГОВАЯ СТАТИСТИКА:")
print(f"Всего системных вызовов: {len(df)}")
print(f"Разрешено (ALLOW): {len(df[df['Decision'] == 'ALLOW'])}")
print(f"Предупреждение (LIMIT): {len(df[df['Decision'] == 'LIMIT'])}")
print(f"Заблокировано (BLOCK): {len(df[df['Decision'] == 'BLOCK'])}")

