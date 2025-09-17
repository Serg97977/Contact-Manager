import json
import re


class UserError(Exception):
    """
    This error raising in that time when
    system didn't find user

    """

class ContactError(Exception):
    """
    This error raising in that time when
    program doesn't find name of contact in json base

    """

class NameError(Exception):
    """
    This error raising in that time when
    user enter his name/surname with mistake.

    """

class NumberError(Exception):
    """
    This error raising in that time when
    user enter his phone number with mistake

    """

class EmailError(Exception):
    """
    This error raising in that time when
    user enter his email with mistake

    """

class Contacts:
    """
    Create a console application that will allow the user to manage contacts:
    • Add new contacts
    • Edit and delete contacts
    • Search contacts
    • Save data between sessions in a flat file

    This will be like a real address book, but completely in Python
    """

    __data = []
    @classmethod


    def add_contact(cls,name:str, surname:str, phone:int, email:str, **other):
        try:
            cls.name = name.lower()
            if not cls.name.isalpha():
                raise NameError

            cls.surname = surname.lower()
            if not cls.surname.isalpha():
                raise NameError

            cls.phone = phone
            if not cls.phone.isdigit():
                raise NumberError

            cls.email = email.lower()
            x = bool(re.search(r'[a-zA-z0-9]+@+[a-z]+\.[a-z]{,4}$', cls.email))
            if x == True:
                pass
            else:
                raise EmailError

            cls.other = other

            cls.__data.append({'name':cls.name, 'surname':cls.surname, 'phone':cls.phone, 'e-mail':cls.email, 'other':cls.other})

            with open("database.json", 'w') as file:
                json.dump(cls.__data, file, indent=4)


            return 'Your Contact was Successfully Added !'

        except NumberError:
            return "NumberError: Phone number include only digits"

        except NameError:
            return "NameError: Surname couldn't complain any symbols or digits"

        except EmailError:
            return "EmailError: Incorrect Email"



class ManageContact:
    """ MANAGE CONTACT

    We crate alot of functions that user can
    do with his contacts, and all this
    with methods.

    """

    @classmethod
    def search_contact(cls, name:str) -> int|str:

        """ Searching Contact

        In this function user can find contact's number and e-mail :
        name:str
        phone:int
        """

        with open('database.json', 'r+') as file:
            database = json.load(file)

        try:
            for i in database:
                    if i['name'] == name.lower():
                        return (f"{name}'s e-mail::: {i['e-mail']}, \n "
                                f"{name}'s phone number::: {i['phone']}\n")
            else:
                raise ContactError
        except ContactError:
            return f'ContactError:{name} is Unavailable !!!!'



    @classmethod
    def delete_contact(cls, phone:int=None, name:str=None) -> str:
        """ Deleting Contact

           phone:int
           name:str
           In this part of code user can delete
           contact wich one is he wants.

        """

        with open('database.json', 'r+') as file:
            database = json.load(file)
        try:
            for i in database:
                if i['phone'] == phone or i['name'] == name:
                    user_answer = input(f"{i['name']}/{i['surname']}/{i['phone']} \n"
                                        f"Are you sure you want delete this contact ?\n"
                                        f"YES ///// NO::::::: ")
                    if user_answer.lower() == 'yes':
                        database.remove(i)
                        with open('database.json', 'w') as file:
                            json.dump(database, file, indent=4)
                        return f"Contact has been deleted"
                    elif user_answer.lower() == 'no':
                        return 'How can I help you?'

            else:
                raise ContactError
        except ContactError:
            return f"Contact Error: There's no contact with this name/number !!!"




    @classmethod
    def change_contact_info(cls, user_name:str, user_phone:str):
        """
        Changing contact info

        user_name:str
        user_phone:str
        In this part of code user
        can change contact info's
        for example name,surname...

        """

        with open('database.json', 'r+') as file:
            database = json.load(file)
            try:
                for i in database:
                    if user_name == i['name'] and user_phone == i['phone']:
                        print(i)
                        changes = input('name/surname/phone/email/other \n'
                                        'Enter what do you want to change::::  ')

                        for j in i.keys():
                            if j == changes:
                                new_parameter = input(f"Enter your new {changes}:::: ")
                                i[changes] = new_parameter
                                with open('database.json', 'w') as file:
                                    json.dump(database, file, indent=4)
                                    return f'{i[changes]} changed to - - - -> {new_parameter}'
                            else:
                                return f"Error: There is no parameter {changes}"

                    else:
                        raise UserError
            except UserError:
                return 'UserError: User was not found'


