"""Liaison avec le robot : Bluetooth (bleak) ou simulateur sur PC.

Les deux ont la même forme : envoyer(texte), et appeler recu(texte) pour chaque
message du robot. Le reste du relais ne sait pas lequel est utilisé.
"""
import asyncio

# Module série de type HM-10 : une seule caractéristique, tout passe en texte.
SERIE = "0000ffe1-0000-1000-8000-00805f9b34fb"
# Shield ST : notre serveur GATT à 4 caractéristiques (voir robot.ino).
GATT = "6a617276-6973-4000-8000-00000000000"
COMMANDE, ETAT, CODE, RESET = (GATT + n for n in "1234")


class Bluetooth:
    """Se connecte au robot, et se reconnecte tout seul si la liaison tombe."""

    def __init__(self, adresse, recu, connexion):
        self.adresse, self.recu, self.connexion = adresse, recu, connexion
        self.client = None
        self.serie = True
        self.reste = ""

    async def tourner(self):
        from bleak import BleakClient
        while True:
            try:
                async with BleakClient(self.adresse, timeout=15) as client:
                    self.serie = client.services.get_characteristic(SERIE) is not None
                    self.reste = ""
                    await client.start_notify(SERIE if self.serie else ETAT, self._notification)
                    self.client = client
                    self.connexion(True)
                    await self.envoyer("?")
                    while client.is_connected:
                        await asyncio.sleep(0.5)
            except Exception as erreur:  # robot éteint, trop loin... on réessaie
                print("Bluetooth :", erreur or type(erreur).__name__, flush=True)
            self.client = None
            self.connexion(False)
            await asyncio.sleep(2)

    def _notification(self, _, donnees):
        texte = bytes(donnees).decode("ascii", "ignore")
        if not self.serie:
            self.recu(texte.strip("\0\r\n "))
            return
        # En série, un message peut arriver en plusieurs morceaux.
        self.reste += texte
        *lignes, self.reste = self.reste.split("\n")
        for ligne in lignes:
            if ligne.strip():
                self.recu(ligne.strip())

    async def envoyer(self, message):
        if self.client is None:
            raise ConnectionError("robot non connecté")
        if self.serie:
            await self.client.write_gatt_char(SERIE, (message + "\n").encode(), response=False)
        elif message.startswith("C:"):
            await self.client.write_gatt_char(COMMANDE, message[2:].encode(), response=True)
        elif message.startswith("K:"):
            await self.client.write_gatt_char(CODE, message[2:].encode(), response=True)
        else:
            await self.client.write_gatt_char(RESET, bytes([message == "R"]), response=True)


class Simulateur:
    """Lance le programme tests/simulateur, qui a la même logique que le robot."""

    def __init__(self, programme, recu, connexion):
        self.programme, self.recu, self.connexion = programme, recu, connexion
        self.processus = None

    async def tourner(self):
        self.processus = await asyncio.create_subprocess_exec(
            *self.programme, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE)
        self.connexion(True)
        while ligne := await self.processus.stdout.readline():
            self.recu(ligne.decode().strip())
        self.connexion(False)

    async def envoyer(self, message):
        if self.processus is None:
            raise ConnectionError("simulateur non lancé")
        self.processus.stdin.write((message + "\n").encode())
        await self.processus.stdin.drain()
