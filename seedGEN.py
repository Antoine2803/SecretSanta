import hashlib
import random
import string
import sys

def str2bool(v):
    if isinstance(v, bool):
        return v
    if v.lower() in ('yes', 'true', 't', 'y', '1'):
        return True
    elif v.lower() in ('no', 'false', 'f', 'n', '0'):
        return False
    else:
        print("Failed to parse bool, returned default value False")
        return False

def parseNbFamily(data):
    seen = []
    for l in data:
        if l[1] in seen:
            continue
        else:
            seen.append(l[1])
    return len(seen)

def getDataFromFile(fileName):
    file = open(fileName, 'r')
    data = []
    for l in file:
        splited = l.strip().split(';')
        data.append((splited[0], int(splited[1])))
    return data

IN_FILE = sys.argv[1]
N = sys.argv[2]
KEEP_PWD= str2bool(sys.argv[3])
SIMPLE_PWD = str2bool(sys.argv[4]) # same mdp for a family
PWD_SIZE = int(sys.argv[5])

if (KEEP_PWD):
    print(f"seed avec data='{IN_FILE}', N={N}, et garder ancient mdp={KEEP_PWD}")
else:
    print(f"seed avec data='{IN_FILE}', N={N}, garder ancient mdp={KEEP_PWD}, mdp simple={SIMPLE_PWD}, et taille mdp={PWD_SIZE}")

DATA = getDataFromFile(IN_FILE)

NB_FAMILY = parseNbFamily(DATA)

def print_seed_credential(file, name, family, password_hash, last = False):
    v = ","
    if last:
        v = ""
    file.write("\t{\n" \
                    "\t\t\"model\": \"SecretSanta.Credentials\",\n" \
                    "\t\t\"fields\": {\n" \
                        "\t\t\t\"uid\": \""+name+"\",\n" \
                        "\t\t\t\"family\": "+str(family)+",\n" \
                        "\t\t\t\"password\": \""+str(password_hash)+"\"\n"
                    "\t\t}\n")
    file.write("\t}"+v+"\n")
             
def print_seed_pool(file, name, family, last = False):
    v = ","
    if last:
        v = ""
    file.write("\t{\n" \
                    "\t\t\"model\": \"SecretSanta.Pool\",\n" \
                    "\t\t\"fields\": {\n" \
                        "\t\t\t\"name\": \""+name+"\",\n" \
                        "\t\t\t\"family\": "+str(family)+"\n" \
                    "\t\t}\n")
    file.write("\t}"+v+"\n")

if not(KEEP_PWD):
    file = open("passwords_"+N+".txt", "w")

    if SIMPLE_PWD:
        for i in range(0, NB_FAMILY):
            file.write(str(i) + " " +''.join(random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k=PWD_SIZE)) + '\n')
    else:
        for i in range(0, len(DATA)):
            file.write(DATA[i][0] + " " +''.join(random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k=PWD_SIZE)) + '\n')

    file.close()

try:
    file = open("passwords_"+N+".txt", "r")
except:
    print("\033[1m" + "\033[91m" + "ERROR: " + "\033[0m" + "\033[91m" + "Cannot read the Nth password file try to launch setup.sh with " + "\033[1m" + "KEEP_PWD=False")
    exit(1)

seeder = open("seed/data_"+N+".json", "w")

# Write correctly the seeder file
seeder.write("[\n")

for i in range(0, len(DATA)):
    if SIMPLE_PWD:
        if i > 0:
            if DATA[i-1][1] != DATA[i][1]:
                line = file.readline()
        else:
            line = file.readline()
    else:
        line = file.readline()
    passw = line.strip().split(" ")[1]
    h = hashlib.sha256(bytes(passw, 'ascii')).hexdigest()
    print_seed_credential(seeder, DATA[i][0], DATA[i][1], h)
    print_seed_pool(seeder, DATA[i][0], DATA[i][1], i == len(DATA) -1)

seeder.write("]\n")
