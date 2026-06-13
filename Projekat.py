import time  # uvoz biblioteke za rad sa vremenom (treba nam da belezimo kad je proces stigao)

# 1. KLASA PROCES

class Proces:
    def __init__(self, ime, prioritet):
        self.ime = ime  # cuvamo ime procesa (npr "spotify")
        self.prioritet = prioritet  # cuvamo prioritet (veci broj = vazniji proces)
        # time.time() uzima trenutno vreme u sekundama sa puno decimala
        # to nam sluzi kao da znamo tacan redosled dolaska
        self.vreme_dolaska = time.time()

    def __str__(self):
        # ova metoda sluzi da kada napisemo print(proces), dobijemo ok tekst umesto cudnih koda iz memorije
        return f"Proces: {self.ime} | Prioritet: {self.prioritet}"


# 2. KLASA MAX-HEAP (Struktura podataka)

class MaxHeap:
    def __init__(self):
        self.heap = []  # Heap interno predstavljamo kao obicnu praznu python listu (niz)

    def ubaci(self, proces):
        self.heap.append(proces)  # korak 1: novi proces uvek lepimo na sam kraj liste
        # korak 2: posto je na kraju, mozda krsi pravilo Heapa, pa ga guramo nagore (Bubble-Up)
        # len(self.heap) - 1 je indeks tog novog elementa koji je tek ubacen
        self._bubbli_gore(len(self.heap) - 1)

    def izbaci_najveci(self):
        if len(self.heap) == 0:
            return None  # ako je Heap prazan, nemamo sta da izbacimo
        if len(self.heap) == 1:
            return self.heap.pop()  # ako ima samo jedan element, samo ga izbrisi i vrati
        
        koren = self.heap[0]  # korak 1: zapamtimo sta je na vrhu (indeks 0 je koren sa najvecim prioritetom)
        self.heap[0] = self.heap.pop()  # korak 2: skinemo zadnji element sa kraja liste i stavimo ga na vrh
        self._bubbli_dole(0)  # korak 3: Taj novi element na vrhu sad spustamo dole dok ne nadje svoje mesto
        return koren  # vracamo onaj proces koji je bio najvazniji

    def _da_li_ima_prednost(self, p1, p2):
        # pomocna funkcija koja uporedjuje dva procesa (p1 i p2)
        if p1.prioritet > p2.prioritet:
            return True  # p1 ima prednost jer mu je prioritet veci
        
        # kljucni uslov za fer-plej (fifs first in first served)
        # ako su prioriteti isti, gledamo vreme dolaska
        if p1.prioritet == p2.prioritet:
            # p1 ima prednost ako je stigao ranije (njegovo vreme je manje)
            return p1.vreme_dolaska < p2.vreme_dolaska
        return False  # u svim ostalim slucajevima, p1 nema prednost

    def _bubbli_gore(self, i):
        roditelj = (i - 1) // 2  # matematicka formula da nadjemo indeks roditelja za element na indeksu i
        
        # dok god nismo stigli do vrha (i > 0) i ako trenutni element ima prednost nad svojim roditeljem
        if i > 0 and self._da_li_ima_prednost(self.heap[i], self.heap[roditelj]):
            # zameni im mesta u listi (trenutni ide gore, roditelj ide dole)
            self.heap[i], self.heap[roditelj] = self.heap[roditelj], self.heap[i]
            # nastavi rekurzivno da guras isti element nagore sa njegove nove pozicije (indeks roditelja)
            self._bubbli_gore(roditelj)

    def _bubbli_dole(self, i):
        najveci = i  # pretpostavljamo da je trenutni roditelj na indeksu 'i' najveci u svojoj familiji
        levo = 2 * i + 1  # formula za indeks levog djeteta
        desno = 2 * i + 2  # formula za indeks desnog djeteta

        # ako levo dete postoji u listi i ima prednost u odnosu na trenutno najveceg
        if levo < len(self.heap) and self._da_li_ima_prednost(self.heap[levo], self.heap[najveci]):
            najveci = levo  # onda levo dete postaje novi kandidat za zamenu

        # ako desno dete postoji u listi i ima prednost u odnosu na trenutno najveceg
        if desno < len(self.heap) and self._da_li_ima_prednost(self.heap[desno], self.heap[najveci]):
            najveci = desno  # onda desno dete postaje novi kandidat za zamenu

        # ako se ispostavi da najveci nije vise pocetni roditelj 'i' (nađeno je vece dete)...
        if najveci != i:
            # zameni mesta roditelju i tom najvecem detetu
            self.heap[i], self.heap[najveci] = self.heap[najveci], self.heap[i]
            # nastavi da spustas taj element dole kroz stablo rekurzivno
            self._bubbli_dole(najveci)
            
    def da_li_je_prazan(self):
        # vraca True ako je duzina liste nula (nema vise procesa), inace vraca False
        return len(self.heap) == 0


# 3. SIMULACIJA CPU SCHEDULER-A (Glavni program)

def pokreni_simulaciju():
    scheduler = MaxHeap()  # ovde se pravi objekat rasporedjivaca (prazan Heap)

    print("--- 1. Kreiranje i dodavanje procesa u sistem ---")
    
    # kreiramo prvi proces za Spotify (prioritet 3)
    p1 = Proces("Slušanje muzike (Spotify)", prioritet=3)
    scheduler.ubaci(p1)  # ubacujemo ga u Heap
    print(f"Dodat -> {p1}")
    time.sleep(0.01)  # pravi se pauza od 10 milisekundi da sledeci proces dobije kasnije vreme u sistemu

    # kreira se kriticna sistemska greška (prioritet 10)
    p2 = Proces("Sistemski Error (Kritično!)", prioritet=10)
    scheduler.ubaci(p2)
    print(f"Dodat -> {p2}")
    time.sleep(0.01)

    # prave se dva procesa sa istim prioritetom (5). Word PRVI.
    p3 = Proces("MS Word - Kuckanje seminarskog", prioritet=5)
    scheduler.ubaci(p3)
    print(f"Dodat -> {p3}")
    time.sleep(0.01)

    # Chrome DRUGI (on ima milisekundu kasnije vreme dolaska)
    p4 = Proces("Google Chrome - Otvoreno 50 tabova", prioritet=5)
    scheduler.ubaci(p4)
    print(f"Dodat -> {p4}\n")

    print("--- 2. CPU izvršavanje po prioritetu ---")
    
    brojac = 1  # obican brojac koraka za lepsi ispis u terminalu
    
    # dok god raspoređivač NIJE prazan (ima procesa koji čekaju)
    while not scheduler.da_li_je_prazan():
        trenutni_proces = scheduler.izbaci_najveci()  # Heap nam automatski daje onaj sa vrha (najbitniji)
        # ispisuje se sta CPU trenutno radi
        print(f"Korak {brojac}: CPU izvršava -> [{trenutni_proces.ime}] (Prioritet: {trenutni_proces.prioritet})")
        brojac += 1  # povecava se korak za jedan
        time.sleep(0.5)

    print("\n[STATUS] Svi procesi su uspješno obrađeni. CPU je slobodan!")

# ova provera osigurava da se simulacija pokrene automatski samo ako se pokrene ovaj konkretni fajl
if __name__ == "__main__":
    pokreni_simulaciju()