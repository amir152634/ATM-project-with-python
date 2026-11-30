decreased=[]
increased=[]
audience={'balance':0,
         'decreased':decreased,
         'increased':increased,
         'pin':2025,
         }
LEN_TRY_PIN=3
print('Hello, Welcome to the ATM!')
print('to continue, Enter an option from the menu:')
def Deposit():
    len_try_pind=[]
    pind=input('Enter the PIN:')
    try:
        if int(pind)==audience['pin']:
            while True:
                request_deposit=input('How much money do you want to deposit:')
                try:
                    audience['balance']=audience['balance']+int(request_deposit)
                    increased.append(request_deposit)
                    print('deposited:',request_deposit)
                except ValueError:
                    pass
                if request_deposit=='exit':
                    print('Operation completed! Your current balance:',audience['balance'])
                    break 
    except ValueError:
        print('Operation Completed! Your current balance:',audience['balance'])
    try:
        if int(pind)!=audience['pin']:
            try:
                while True:
                    pinda=input('Enter the correct PIN or enter exit to quit:')
                    if int(pinda) ==audience['pin']:
                        while True:
                            request_depositt=input('How much money do you want to deposit:')
                            try:
                                audience['balance']=audience['balance']+int(request_depositt)
                                increased.append(request_depositt)
                                print('DEPOSITED:',request_depositt)
                            except ValueError:
                                pass
                            if request_depositt=='exit':
                                break
                    elif int(pinda)!= audience['pin']:
                        len_try_pind.append(pinda)
                        print(f'Incorrect PIn,try again, you killed {len(len_try_pind)} chance')
                        if len(len_try_pind)==LEN_TRY_PIN:
                            print('Too many incorrect PINs')
                            break
            except ValueError:
                print('Operation completed! Your current balance:',audience['balance'])
                pass
    except ValueError:
        print('Operation completed! Your current balance:',audience['balance'])
        pass


def Withdraw():
    len_try_pinh=[]
    pinh=input('Enter the PIN:')
    try:
        if int(pinh)==audience['pin']:
            while True:
                request_withdraw=input('How much money do you want to withdraw:')
                if int(audience['balance'])!=0 and int(request_withdraw)<audience['balance']:
                    audience['balance']=audience['balance']-int(request_withdraw)
                    decreased.append(request_withdraw)
                    print('WITHDRAWN:',request_withdraw)
                elif int(audience['balance'])==0 or int(request_withdraw)>audience['balance']:
                    print('insufficient credit')
                    pass
                if request_withdraw=='exit':
                    print('Operation completed! Your current balance:',audience['balance'])
                    break 
    except ValueError:
        print('Operation Completed! Your current balance:',audience['balance'])
    try:
        if int(pinh)!=audience['pin']:
            try:
                while True:
                    pinha=input('Enter the correct PIN or enter exit to quit:')
                    if int(pinha) ==audience['pin']:
                        while True:
                            request_withdraww=input('How much money do you want to withdraw:')
                            if int(audience['balance'])!=0 and int(request_withdraww)<audience['balance']:
                                audience['balance']=audience['balance']-int(request_withdraww)
                                decreased.append(request_withdraww)
                                print('WITHDRAWN:',request_withdraww)
                            elif audience['balance']==0 or int(request_withdraww)>audience['balance']:
                                print('insufficient credit')
                                pass
                            if request_withdraww=='exit':
                                break
                    elif int(pinha)!= audience['pin']:
                        len_try_pinh.append(pinha)
                        print(f'Incorrect PIn,try again, you killed {len(len_try_pinh)} chance')
                        if len(len_try_pinh)==LEN_TRY_PIN:
                            print('Too many incorrect PINs')
                            break
            except ValueError:
                print('Operation completed! Your current balance:',audience['balance'])
                pass
    except ValueError:
        print('Operation completed! Your current balance:',audience['balance'])
        pass
def Show_Balance():
    print('Hello, welcome to the ATM!')
    len_try_pinb=[]
    pinb=input('Enter the PIN:')
    if int(pinb)==audience['pin']:
        print('Your current balance:',audience['balance'])
    elif int(pinb)!=audience['pin']:
        print('Incorrect PIN, try again')
        while True:
            pinba=input('Enter the correct PIN:')
            if int(pinba)==audience['pin']:
                print('Your current balance:',audience['balance'])
                break
            else:
                len_try_pinb.append(pinba)
                if len(len_try_pinb)==LEN_TRY_PIN:
                    print('Too many incorrect PINs!')
                    break
def Change_PIN():
    print('Hello, welcome to the ATM!')
    len_try_pinc=[]
    pinc=input('Enter the PIN:')
    if int(pinc)==audience['pin']:
        request_change=input('Enter your new PIN:')
        audience['pin']=int(request_change)
        print(f'your new PIN is {request_change}')
    elif int(pinc)!=audience['pin']:
        print('Incorrect PIN, try again')
        while True:
            pinca=input('Enter the correct PIN:')
            if int(pinca)==audience['pin']:  
                request_change=input('Enter your new PIN:')
                audience['pin']=int(request_change)
                print(f'your new PIN is {request_change}')
                break
            elif int(pinca)!=audience['pin']: 
                len_try_pinc.append(pinca)
                if len(len_try_pinc)==LEN_TRY_PIN:
                    print('Too many incorrect PINs!')
                    break 
def Info():
    print('Hello, welcome to the ATM!')
    len_try_pini=[]
    pini=input('Enter the PIN:')
    if int(pini)==audience['pin']:
        print('your info:',audience!=audience['pin'])
    elif int(pini)!=audience['pin']:
        print('Incorrect PIN, try again')
        while True:
            pinia=input('Enter the correct PIN:')
            if int(pinia)==audience['pin']:
                print('your info:',audience!=audience['pin'])
                break
            else:
                len_try_pini.append(pinia)
                if len(len_try_pini)==LEN_TRY_PIN:
                    print('Too many incorrect PINs!')
                    break
while True:
    print('1.Deposit')
    print('2.Withdraw')
    print('3.Info')
    print('4.Show_Balance')
    print('5.Change_PIN')
    print('6.exit')
    request=input('choose an option from menu:')
    if request=='Deposit':
        Deposit()
    elif request=='Withdraw':
        Withdraw()
    elif request=='Info':
        Info()       
    elif request=='Show_Balance':
        Show_Balance()
    elif request=='Change_PIN':
        Change_PIN()
    elif request=='exit':
        print('thanks for using our ATM,see you next time')
        break
    else:
        print('enter only the option in the menu:')
