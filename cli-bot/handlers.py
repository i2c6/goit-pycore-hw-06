import functools
from models import Record


class BotError(Exception):
    pass


def input_error(func):
    @functools.wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        # ValueError для помилок валідації з класу Phone
        except (BotError, ValueError) as e:
            return str(e)
    return inner


def parse(user_input):
    if not user_input.strip():
        return '', []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args


@input_error
def add(args, book):
    if len(args) != 2:
        raise BotError('Usage: add [name] [phone]')
    name, phone = args
    
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = 'Contact added.'
    else:
        message = 'Contact updated.'
        
    record.add_phone(phone)
    return message


@input_error
def change(args, book):
    if len(args) != 3:
        raise BotError('Usage: change [name] [old_phone] [new_phone]')
    name, old_phone, new_phone = args
    
    record = book.find(name)
    if not record:
        raise BotError('Contact not found.')
    
    record.edit_phone(old_phone, new_phone)
    return 'Phone updated.'


@input_error
def get_phone(args, book):
    if not args:
        raise BotError('Enter the name for the command.')
    name = args[0]
    record = book.find(name)
    if not record:
        raise BotError('Contact not found.')
    return str(record)


@input_error
def get_all(book):
    if not book.data:
        return 'Contact list is empty.'
    return '\n'.join([str(record) for record in book.data.values()])