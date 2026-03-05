from handlers import *
from models import AddressBook


def main():
    book = AddressBook()
    
    commands = {
        'hello': lambda args, book: 'How can I help you?',
        'add': add,
        'change': change,
        'phone': get_phone,
        'all': lambda args, book: get_all(book)
    }
    
    print('Welcome to the assistant bot!')
        
    while True:
        user_input = input('Enter a command: ')
        cmd, args = parse(user_input)

        if cmd in ['close', 'exit']:
            print('Good bye!')
            break

        handler = commands.get(cmd)
        if handler:
            print(handler(args, book))
        else:
            print('Invalid command.')
    

if __name__ == '__main__':
    main()