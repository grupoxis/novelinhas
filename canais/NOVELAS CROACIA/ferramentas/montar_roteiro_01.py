# Gera o TXT do roteiro croata a partir da estrutura de planos do roteiro espanhol 01
import re, os
D = os.path.dirname(os.path.abspath(__file__))
ES = os.path.join(D, "../../NOVELAS ESPANHOL/roteiros/ROTEIRO_01_LA_NOCHE_DE_BODAS/ROTEIRO_01_LA_NOCHE_DE_BODAS.txt")
OUT = os.path.join(D, "../roteiros/ROTEIRO_01_BRACNA_NOC/ROTEIRO_01_BRACNA_NOC.txt")
NM = {"Valeria": "Lucija", "Aurelio": "Ante", "Iván": "Domagoj", "Lupe": "Tonka", "Rodrigo": "Mate"}
CAP = {1: "Bračna noć [SalonVile, noite]", 2: "Deset dana [DvoristeNone, Split, fim de tarde, uma semana antes]", 3: "Ponuda koja se ne odbija [KavanaRiva, manhã]",
 4: "Samo papir [VrtVjencanje, quinta, tarde]", 5: "Iza vrata [SalonVile, madrugada, mesma noite do cap. 1]", 6: "Kava iz džezve [Blagovaonica, manhã]",
 7: "Matine naočale [BiljeznikInt / BiljeznikExt, manhã]", 8: "Sedam godina masline [Maslinik, tarde]", 9: "Iza stakla [UredUljare, noite]",
 10: "Potpisi nestaju [AutoInt, noite; Lucija dirige]", 11: "Bolje bez posla nego bez obraza [DvoristeNone, sábado, manhã]", 12: "Pri zdravoj pameti [HodnikSuda, segunda, manhã]",
 13: "Sad jer želim [SalonVile, noite, uma semana depois]"}
F = {1:"Skini prsten, Lucija. Ovaj brak nije ono što misliš.",3:"Tri sata sam vam žena, a već me tjerate?",4:"Ne tjeram te. Vrata su otključana, a ključ je tvoj.",
5:"Ali prije nego odeš, pročitaj ovo.",6:"Ovo je ugovor za kuću moje none. Piše da sam je prodala.",7:"I potpis je moj. Ali ja ovo nikad nisam potpisala.",
8:"Star je godinu dana. A kupac je moja tvrtka.",9:"Vaša tvrtka? Znači, vi ste nam uzeli kuću?",10:"Nisam ja. Netko je iskoristio tvoj potpis. Netko kome vjeruješ.",
12:"Tata, otvori vrata! Znam da si joj već pokazao.",13:"Ako otvorim ta vrata, taj papir nestaje još noćas.",14:"Onda ih nemojte otvoriti. Noćas sam još uvijek vaša žena.",
16:"Sutra u osam, doručak. Reći ću ti zašto sam te oženio.",
18:"Ako je to još jedan račun, stavi ga pod teglu, k ostalima.",19:"Nalog za iseljenje, nona. Kažu da smo prodale kuću.",20:"Prodale? Ja ne prodajem ni kokoš, dušo. Tko je potpisao?",
21:"Piše da sam ja, prije godinu dana. Imamo deset dana za iseljenje.",22:"Četrdeset godina sam u ovoj kući. Ovdje si prohodala.",
25:"Vidio sam kuvertu na vratima. Radim kod bilježnika, dajte da pogledam.",26:"Mate, ti znaš da ja ovu kuću nikad ne bih prodala.",
27:"Znam. Ali papir kaže drugo. A protiv papira se ne može.",28:"Tko kaže da se ne može, taj ne želi ni pokušati.",
31:"Gospođice Perić, prije godinu dana vratili ste mi izgubljeni sat.",32:"Gospodin sa starim džepnim satom? Htjeli ste mi dati cijelo bogatstvo.",
33:"A vi niste uzeli ni euro. Danas nudim nešto što nećete moći odbiti.",34:"To u filmovima kažu točno prije nego što krene po zlu.",
35:"Udajte se za mene. Samo na papiru. A vaša nona zadržava kuću.",37:"Vi imate šezdeset devet, ja dvadeset jednu. Ljudi će pričati.",
38:"Ljudi uvijek pričaju. Meni treba žena koju nitko ne može kupiti.",39:"A zašto baš ja? Tisuću žena bi vam reklo da.",40:"Baš zato. Tisuću bi reklo da. A vi ste mi vratili sat.",
42:"Tata, čekaju te na sastanku. A gospođica je...?",43:"Moja zaručnica. Vjenčanje je u četvrtak. Pozvan si.",
46:"Ako se predomisliš, samo mi namigni i bježimo na prvi trajekt.",47:"Neću se predomisliti. To je samo papir, nona. Deset minuta.",48:"Papiri su najteži, dušo. Pitaj našu kuću.",
49:"Luce, još nije kasno. Taj čovjek će te iskoristiti.",50:"Prije godinu dana tražio si da ti vjerujem. I vjerovala sam.",51:"Zato ti i govorim. Ništa ne potpisuj dok meni ne pokažeš.",
52:"Tata, u ponedjeljak je ročište. S ovim vjenčanjem sudac ti neće vjerovati.",53:"U ponedjeljak će sudac vidjeti oženjenog čovjeka pri zdravoj pameti.",
55:"Otišao je. Kad mu ne otvorim, uvijek ide svom odvjetniku.",56:"A što će vašem sinu kuća moje none?",57:"Ne treba mu kuća, nego zemljište. Cijelu ulicu želi pretvoriti u hotel.",
58:"A kako je došao do mog potpisa?",59:"To ne znam. Ali netko mu ga je dao. I ti ga poznaješ.",61:"A vi? Zašto je vama trebala prava supruga?",
62:"U ponedjeljak moj sin traži od suda da mi oduzme poslovnu sposobnost.",63:"Žena se tome može usprotiviti. I sud je mora saslušati.",
64:"Znači, niste me kupili. Zaposlili ste me kao odvjetnicu.",65:"Kao odvjetnicu, ženu i svjedokinju. I to bez plaće, što je najgore.",
67:"Kava iz džezve, topla pogača i ljuta žena. Dobar početak.",68:"Nisam ljuta. Sastavljam popis sumnjivaca.",69:"I tko je prvi na tom popisu?",
70:"Vaš sin. Pa njegov odvjetnik. Pa čovjek koji vam kuha kavu.",71:"Taj čovjek sam ja. Kuham je sam otkad mi je umrla žena.",73:"A kako se zvala vaša pokojna žena?",
74:"Marija. Trideset godina zajedno. Ona je znala odakle dolazi svaki potpis.",76:"Ovaj potpis ima crticu na kraju. Tako sam potpisala samo jednom u životu.",77:"A gdje je to bilo, Lucija?",
78:"Na molbi za stipendiju, prije godinu dana. Pomogao mi je Mate.",
81:"Ako mali laže, popravljat će naočale. Tako je radio još kao dijete.",82:"Nona, došla sam samo pitati. Nikoga ne optužujem.",83:"Luce! Udala si se za milijunaša, a dolaziš k meni?",
84:"Stipendija od prošle godine. Gdje je papir koji sam potpisala?",85:"Poslao sam ga na fakultet. Ne sjećam se, bilo je sto papira.",87:"Na fakultetu kažu da nikad nije stigao.",
88:"Onda se izgubio. Takva je birokracija. Još nešto, gospođo Šimunović?",89:"Ima. Čiji je onaj novi auto pred vratima? Baš je lijep.",90:"Auto je posuđen. Od jednog prijatelja.",
91:"Dvaput naočale, dušo. Taj se mali prodao.",92:"A ja sam mu vjerovala. Čak i na vlastitom vjenčanju.",
95:"Maslina tek nakon sedam godina pošteno rodi. Otac je govorio: baš kao čovjek.",96:"A koliko je godina vama trebalo?",97:"Šezdeset devet. I još nisam gotov.",
98:"Znam tko je uzeo moj potpis. Mate. Ali nemam kako to dokazati.",99:"Tko laže, taj se umori. Treba mu dati vremena, kao maslini.",100:"Nemamo vremena. Ročište je u ponedjeljak.",
101:"A vaš lijek za srce? Vidjela sam neotvorenu kutiju.",102:"Prestao sam ga piti. Gorak je, a nitko me nije podsjećao.",103:"E, sad imate ženu. Jedna tableta uz doručak, ili vam naplaćujem.",
107:"Bila je kod bilježnika? I što si joj rekao?",108:"Da se molba izgubila. Ali nona je vidjela auto.",109:"Rekao sam ti da ga ne voziš do ponedjeljka.",
110:"A ako Lucija bude pričala sa sucem? Sad mu je žena.",111:"Nijedan sudac neće vjerovati konobarici koja se udala za bolesnog starca.",
113:"U ponedjeljak otac gubi pravo potpisa, a taj brak više ništa ne vrijedi.",114:"Ja sam samo htio auto. Ne želim probleme.",115:"Tko je tamo? Ima li koga?",
117:"Vidio te je. Sad zna da znaš.",118:"Neka zna. Dosta mi je da drugi odlučuju umjesto mene.",119:"U jednom je Domagoj u pravu. Sudac neće vjerovati mladoj djevojci.",
120:"Onda neka vjeruje Mati. On će priznati.",122:"A kako ćeš ga u to uvjeriti?",123:"Onim što ga jedino boli. Svojoj mami nikad nije znao lagati.",
124:"Lucija, ako ovo pođe po zlu, vraćam ti slobodu. Potpisat ću ti.",125:"Nemojte mi ništa potpisivati. U ovoj obitelji potpisi nestaju.",
127:"Sjedni, Mate. Tvoja mama stiže. Ja sam je zvala.",128:"Moja mama? Nona Tonka, nemojte nju miješati u ovo.",129:"Ti si je umiješao onog dana kad si uzeo kuću njezinoj kumi.",
130:"Za ovim stolom deset godina smo zajedno pisali zadaću.",131:"Domagoj je rekao da nitko neće izgubiti. Da će vam dati drugi stan.",132:"I ti si mu povjerovao? S mojim kopiranim potpisom?",
133:"Sačuvao sam originalnu molbu. S nje su precrtali potpis.",135:"Onda ćeš to u ponedjeljak sam reći. Pred sucem.",136:"Ali onda ću sigurno dobiti otkaz.",137:"Bolje bez posla nego bez obraza, sinko. Obraz se ne vraća.",
140:"Došao si sa ženom. Kako dirljivo. Sudac te čeka, tata.",141:"A ja čekam tebe, sine. Već godinu dana.",142:"O čemu ti to pričaš, tata?",143:"Gotovo je. Predao sam originalnu molbu. Sudac je ima.",
145:"Kuća moje none nikad nije prodana. A moj muž dobro zna što potpisuje.",146:"Tata, samo sam htio da tvrtka raste.",147:"Tvrtka raste iz masline, sine. Ne iz tuđih potpisa.",
148:"Više nisi direktor. I noni Tonki ćeš platiti svaki dan straha.",
150:"Ovo je poništenje braka. Ništa mi više ne duguješ. Slobodna si.",151:"A tableta uz doručak? Tko će vas podsjećati?",152:"Namjestit ću alarm. I mi stari znamo učiti.",
153:"Rekli ste mi zašto ste me oženili. Sad mi recite zašto me puštate.",154:"Oženio sam te da te spasim. Ne želim da ostaneš iz dužnosti.",156:"Prvi put sam ga stavila zbog none.",
158:"Sad ga stavljam jer ja to želim. Uz jedan uvjet.",159:"A koji je to uvjet, Lucija?",160:"Doručak u osam. Tableta, kava iz džezve, i učite me o maslinama.",162:"Maslini treba sedam godina, Lucija.",
163:"Pa onda počnimo već danas, Ante.",164:"Moja kuća, moja kokoš, i moja unuka udana za čovjeka koji zna što potpisuje."}
A = {2:"Lucija tira a aliança e deixa sobre a mesa",11:"Lucija prende a respiração",15:"Lucija pega a aliança e coloca de novo",17:"Pátio de pedra em Split, vasos, parreira, varal",23:"Lucija, olhos marejados, olha o pátio",
24:"Mate entra pelo portão",29:"Mate desvia o olhar",30:"Riva ao amanhecer, palmeiras, barcos, café",36:"Lucija parada com a bandeja na mão",41:"Domagoj atravessa a Riva em direção à mesa",44:"Domagoj sorri sem vontade",
45:"Jardim da vila de pedra em Brač, oliveiras, lavanda, mar ao fundo",54:"Domagoj trava o maxilar",60:"Lucija olha a aliança na mão",66:"Cada um na sua poltrona, ela junto à janela",72:"Lucija baixa o olhar, a raiva passa",
75:"Lucija abre a pasta e procura a assinatura com o dedo",79:"Ante pousa a xícara devagar",80:"Fachada de pedra do cartório em Split",86:"Tonka observa Mate mexer nos óculos",93:"Olival com muros de pedra seca e o mar Adriático",
94:"Ante e Lucija caminham entre as oliveiras",104:"Ante sorri de verdade pela primeira vez",105:"Lagar de azeite de pedra, luzes quentes, noite",106:"Lucija caminha pelo corredor até a porta de vidro",112:"Lucija atrás do vidro tapa a boca",
116:"Carro branco desce a estrada entre olivais, faróis acesos",121:"Os dois de costas, estrada escura no para-brisa",126:"Ante ri em silêncio",134:"Mate tira um envelope da mochila e põe na mesa",138:"Mate concorda, vencido",
139:"Fachada do tribunal em Split",144:"Domagoj fica imóvel",149:"Domagoj sozinho no corredor",155:"Lucija tira a aliança e deixa sobre a anulação",157:"Lucija coloca a aliança outra vez",161:"Ante emocionado, sem palavras"}
H = """ROTEIRO 01 — BRAČNA NOĆ
Título: Imala je 21, on je bio 69-godišnji milijunaš — Tajna bračne noći...
Idioma das falas: croata (hr-HR, com cor da Dalmácia). Sem narrador. 164 clipes, cerca de 16 min. Mesma história do canal espanhol, ambientada na Croácia.
Formato: NNN [PLANO] duração | FRENTE: quem fala, virado para a câmera | COSTAS: quem ouve | NOME: fala

PERSONAGENS
- LUCIJA PERIĆ (21): konobarica (garçonete) na Riva de Split. Neta criada pela nona.
- ANTE ŠIMUNOVIĆ (69): dono de um lagar de azeite em Brač. Viúvo de Marija. Humor seco, coração delicado.
- DOMAGOJ (38): filho de Ante, diretor da empresa. Quer transformar a rua da nona em hotel.
- NONA TONKA (72): avó de Lucija. Casa de pedra no bairro Varoš, em Split.
- MATE (25): ex-namorado, auxiliar no javni bilježnik (cartório). Quando mente, ajeita os óculos.

O QUE MUDOU DO ESPANHOL: agave -> oliveira · tequileira -> lagar de azeite · Tlaquepaque -> Varoš, Split · praça de Tequila -> Riva · fazenda -> vila de pedra em Brač
· carteira devolvida -> relógio de bolso devolvido · estrada da destilaria -> hotel na rua da nona · tocar a orelha -> ajeitar os óculos · fugir correndo -> fugir no primeiro ferry
· café de olla e pan dulce -> kava iz džezve e pogača · "sin vergüenza" -> "bez obraza" (expressão croata).
REGRAS: nada sexual, sem cama, porta destrancada, sem beijo; crime só de papel; consequência para todos.
======================================================================"""
out, ch = [H], 0
for ln in open(ES, encoding="utf-8"):
    m = re.match(r"CAPÍTULO (\d+)", ln)
    if m: ch = int(m[1]); out.append(f"\nCAPÍTULO {ch} — {CAP[ch]}"); continue
    m = re.match(r"^(\d{3}) \[([A-Z0-9+\-]+)\] (\d)s \| (.*)$", ln.strip())
    if not m: continue
    n = int(m[1]); head = f"{m[1]} [{m[2]}] {m[3]}s | "
    if n in A: assert n not in F; out.append(head + A[n] + ". Sem fala."); continue
    w = NM[{"VALERIA":"Valeria","AURELIO":"Aurelio","IVÁN":"Iván","LUPE":"Lupe","RODRIGO":"Rodrigo"}[re.search(r"(VALERIA|AURELIO|IVÁN|LUPE|RODRIGO): ", m[4])[1]]]
    c = re.search(r"COSTAS: ([^|]*)", m[4]); b = [NM[x] for x in re.findall("|".join(NM), c[1])] if c else []
    out.append(head + f"FRENTE: {w}" + (f" | COSTAS: {', '.join(b)}" if b else "") + f" | {w.upper()}: {F[n]}")
open(OUT, "w", encoding="utf-8").write("\n".join(out) + "\n")
L = [l for l in out if re.match(r"\d{3} ", l)]; print(len(L), "clipes;", len(F), "falas")
for l in L:
    if ": " in l and "Sem fala" not in l:
        d = int(re.search(r"\] (\d)s", l)[1]); w = len(l.rsplit(": ", 1)[1].split())
        if w > {4: 9, 6: 14, 8: 20}[d]: print("LONGA", d, w, l)
