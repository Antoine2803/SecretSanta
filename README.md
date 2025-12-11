# Secret Santa

This is a little project made in python with django to implement a secret santa !

## Dependencies

`uv` a python venv manager 

## HOW TO USE 

1. With uv use the command `uv sync` to install dependencies and then `source .venv/bin.activate` to use the venv

2. Create a file with your data, on each line sould be the name/login of each user with their family number (someone with the family numver _x_ cannot pick someone with _x_ as a family number) separeted by a selemicon. So there sould be something like `dupond;0` on each line

3. Create a .env file with your _APP\_KEY_ and set up the other default variables :
    - IN_FILE: the default data file parsed to generate the seeding
    - N: the num of the seeding generated (to avoid crushing previous seeding)
    - KEEP_PWD: keep old passwords, if true skip the next args and also a password file with N should already exist
    - SIMPLE_PWD: if True, generate the same password for all the members of the same family
    - PWD_SIZE: The size of the password generated
    
    You can also config a superuser to use the `/admin/` page from django.

4. Run the seeding command: `./setup.sh IN_FILE N KEEP_PWD SIMPLE_PWD PWD_SIZE` or just `./setup.sh` if you want to use default settings.

5. Lauch the server with `python3 manage.py runserver` (if _DEBUG_=False, you should add the your prod url in the _ALLOWED\_HOSTS_ and also run the command `python3 manage.py collectstatic` to generate the static folder)

6. Go to https://localhost:8000/SecretSanta/ to see the project