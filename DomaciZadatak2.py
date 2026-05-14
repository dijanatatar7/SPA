# 1. pod e 
def prebroj_cifre(n):
    if n < 0:
        n = -n
    if n < 10:
        return 1
    return 1 + prebroj_cifre(n // 10)

# 1. pod g 
def pretvori_u_binarni(n):
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    ostatak = str(n % 2)
    return pretvori_u_binarni(n // 2) + ostatak

# 1. pod o 
def broj_neparnih_cifara(broj):
    if broj < 0:
        broj = -broj
        
    zadnja_cifra = broj % 10
    ostatak_broja = broj // 10
    
    if zadnja_cifra % 2 != 0:
        trenutno_neparnih = 1
    else:
        trenutno_neparnih = 0
    if ostatak_broja == 0:
        return trenutno_neparnih
        
    return trenutno_neparnih + broj_neparnih_cifara(ostatak_broja)

# 1. pod r 
def okreni_string(s):
    if len(s) == 0:
        return ""
    return okreni_string(s[1:]) + s[0]

#############

class JednostrukaLista:
    def __init__(self):
        self.glava = None

    # 2. pod p
    def izdvoj_neparne(self):
        nova_lista = JednostrukaLista()
        cvor = self.glava
        
        while cvor is not None:
            if cvor.vrednost % 2 != 0:
                nova_lista.dodaj_na_kraj(cvor.vrednost)
            cvor = cvor.sledeci
            
        return nova_lista

    # 2. pod u
    def proveri_da_li_su_iste(self, druga_lista):
        prvi = self.glava
        drugi = druga_lista.glava
        
        while prvi is not None and drugi is not None:
            if prvi.vrednost != drugi.vrednost:
                return False
            prvi = prvi.sledeci
            drugi = drugi.sledeci
            
        if prvi is None and drugi is None:
            return True
        else:
            return False
        
#############

# 4.
def ukloni_zadnjih_n(lista, n):
    brojac = 0
    
    while lista.rep is not None and brojac < n:
        lista.obrisi_poslednji()
        brojac += 1
        
    return brojac

#############

# 6.
class CvorStudenta:
    def __init__(self, ime, prezime, godina, prosek):
        self.ime = ime
        self.prezime = prezime
        self.godina = godina
        self.prosek = prosek
        self.sledeci = None
        self.prethodni = None

    def __str__(self):
        return f"{self.ime} {self.prezime} (God: {self.godina}, Prosek: {self.prosek})"


class ListaStudenata:
    def __init__(self):
        self.glava = None
        self.rep = None

    def dodaj_studenta(self, ime, prezime, godina, prosek):
        novi_student = CvorStudenta(ime, prezime, godina, prosek)
        if self.rep is None:
            self.glava = novi_student
            self.rep = novi_student
        else:
            novi_student.prethodni = self.rep
            self.rep.sledeci = novi_student
            self.rep = novi_student

    # a. prosek veci
    def stampaj_bolje_od(self, granica_proseka):
        ukupno_nadjeno = 0
        trenutni = self.glava
        
        while trenutni is not None:
            if trenutni.prosek > granica_proseka:
                print(trenutni)
                ukupno_nadjeno += 1
            trenutni = trenutni.sledeci
            
        return ukupno_nadjeno

    # b. pre indeksa
    def stampaj_unazad_od_indeksa(self, pozicija):
        trenutni = self.glava
        brojac = 0
        
        while trenutni is not None and brojac < pozicija:
            trenutni = trenutni.sledeci
            brojac += 1
            
        if trenutni is None:
            trenutni = self.rep
        else:
            trenutni = trenutni.prethodni
            
        while trenutni is not None:
            print(trenutni, end=" <- ")
            trenutni = trenutni.prethodni

        print("Kraj")

#############

# 8.
class CvorKnjige:
    def __init__(self, sifra, naziv, sifra_autora, cena):
        self.sifra = sifra
        self.naziv = naziv
        self.sifra_autora = sifra_autora
        self.cena = cena
        self.sledeci = None
        self.prethodni = None

    def __str__(self):
        return f"[{self.sifra}] {self.naziv} (Autor: {self.sifra_autora}, Cena: {self.cena} EUR)"


class ListaKnjiga:
    def __init__(self):
        self.glava = None
        self.rep = None

    def dodaj_sortirano(self, sifra, naziv, sifra_autora, cena):
        nova_knjiga = CvorKnjige(sifra, naziv, sifra_autora, cena)
        
        if self.glava is None:
            self.glava = nova_knjiga
            self.rep = nova_knjiga
            return
            
        if cena <= self.glava.cena:
            nova_knjiga.sledeci = self.glava
            self.glava.prethodni = nova_knjiga
            self.glava = nova_knjiga
            return
            
        trenutni_cvor = self.glava
        while trenutni_cvor.sledeci is not None and trenutni_cvor.sledeci.cena <= cena:
            trenutni_cvor = trenutni_cvor.sledeci
            
        nova_knjiga.sledeci = trenutni_cvor.sledeci
        nova_knjiga.prethodni = trenutni_cvor
        
        if trenutni_cvor.sledeci is not None:
            trenutni_cvor.sledeci.prethodni = nova_knjiga
        else:
            self.rep = nova_knjiga
            
        trenutni_cvor.sledeci = nova_knjiga

    def obrisi_min_i_max_cenu(self):
        if self.glava is None:
            return  
            
        najmanja = self.glava.cena
        najveca = self.rep.cena
        
        trenutni_cvor = self.glava
        
        while trenutni_cvor is not None:
            cvor_za_kasnije = trenutni_cvor.sledeci 
            
            if trenutni_cvor.cena == najmanja or trenutni_cvor.cena == najveca:
                if trenutni_cvor.prethodni is not None:
                    trenutni_cvor.prethodni.sledeci = trenutni_cvor.sledeci
                else:
                    self.glava = trenutni_cvor.sledeci
                    
                if trenutni_cvor.sledeci is not None:
                    trenutni_cvor.sledeci.prethodni = trenutni_cvor.prethodni
                else:
                    self.rep = trenutni_cvor.prethodni
                    
            trenutni_cvor = cvor_za_kasnije

    def stampa(self):
        if self.glava is None:
            print("Lista knjiga je prazna.")
            return
            
        trenutni_cvor = self.glava
        while trenutni_cvor is not None:
            print(trenutni_cvor)
            trenutni_cvor = trenutni_cvor.sledeci

#############

# 9 pod c
class Stek:
    def __init__(self):
        self._elementi = []

    def push(self, element):
        self._elementi.append(element)

    def pop(self):
        if self.je_prazan():
            raise IndexError("Ne mozes da vadis iz praznog steka!")
        return self._elementi.pop()

    def je_prazan(self):
        return len(self._elementi) == 0

def parnepar(S1, S2):
    pomocni_stek = Stek()
    while not S1.je_prazan():
        pomocni_stek.push(S1.pop())
        
    while not pomocni_stek.je_prazan():
        broj = pomocni_stek.pop()
        
        if broj % 2 == 0:
            S1.push(broj)
        else:
            S2.push(broj)

# 9. pod g

class CvorStajalista:
    def __init__(self, naziv):
        self.naziv = naziv
        self.putnici = 0
        self.sledeci = None

class KruznaListaTramvaja:
    def __init__(self):
        self.glava = None

    def dodaj_stajaliste(self, naziv):
        novo_stajaliste = CvorStajalista(naziv)
        
        if self.glava is None:
            self.glava = novo_stajaliste
            novo_stajaliste.sledeci = novo_stajaliste
        else:
            trenutno = self.glava
            while trenutno.sledeci != self.glava:
                trenutno = trenutno.sledeci
                
            trenutno.sledeci = novo_stajaliste
            novo_stajaliste.sledeci = self.glava


def simuliraj_tramvaj():
    print("Tramvajska linija")
    broj_stanica = int(input("Koliko stajalista ima na ruti? "))
    
    trasa = KruznaListaTramvaja()
    for i in range(broj_stanica):
        ime = input(f"Unesite naziv {i+1}. stajalista: ")
        trasa.dodaj_stajaliste(ime)
        
    if trasa.glava is None:
        print("Trasa je prazna.")
        return

    trenutna_stanica = trasa.glava
    ukupan_broj_putnika = 0
    
    print("\n Voznja krece!")
    while True:
        print(f"\n[Stanica: {trenutna_stanica.naziv}]")
        izlaz = int(input("Koliko putnika izlazi iz tramvaja? "))
        ulaz = int(input("Koliko putnika ulazi u tramvaj? "))
        
        if izlaz > ukupan_broj_putnika:
            print("Greska: Vise ljudi izlazi nego sto ih ima u tramvaju!")
            ukupan_broj_putnika = 0
        else:
            ukupan_broj_putnika -= izlaz
            
        ukupan_broj_putnika += ulaz
        trenutna_stanica.putnici = ukupan_broj_putnika
        
        print(f"Trenutno u tramvaju: {ukupan_broj_putnika} putnika.")
        
        odluka = input("Da li tramvaj ide na sledecu stanicu? (da/ne): ")
        if odluka.lower() != 'da':
            print("Kraj smene! Svi putnici moraju da napuste tramvaj.")
            break
            
        trenutna_stanica = trenutna_stanica.sledeci

# 10. pod d
def dubina(self, koren):
        if koren is None:
            return 0
        return 1 + max(self.dubina(koren.levo), self.dubina(koren.desno))
