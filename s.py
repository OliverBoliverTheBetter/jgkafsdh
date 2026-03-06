
def user_pass(password, user):
    if len(user) == 6:
        print('HOWAY')
    else:
        print('gog i hate you get 6 characters then talk to me')
    if len(password) >= 8:
        print('MWA love you')
    else:
        print('8 characters or above or else')
#START
pwmword = input('Password or DIE: ')
princess = input('HEWWO USER PLS: ')
princess = princess.lower()
pmword = pwmword.lower()
user_pass(pmword, princess)
print('TRANSACTION COMPLETE, BEEP BOOP')