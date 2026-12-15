import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 600
AUGSTUMS = 400

FONA_KRASA = (35, 45, 38)
SPELETAJA_KRASA = (60, 180, 90)
MONETAS_KRASA = (230, 190, 60)
TEKSTA_KRASA = (255, 255, 255)
ZOMBIJA_KRASA = (180, 40, 45)

ATRUMS = 5
MERKIS = 10

# Sarkanā zombija kustības ātrums (X un Y virzienā)
zombija_atrums_x = 2
zombija_atrums_y = 2


# --- 2. PALĪGFUNKCIJAS DROŠAI POZĪCIJAI ---
def jauna_monetas_vieta(moneta, speletajs, zombijs):
    while True:
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)
        if not moneta.colliderect(speletajs) and not moneta.colliderect(zombijs):
            break

def jauna_zombija_vieta(zombijs, speletajs, moneta):
    drosibas_zona = speletajs.inflate(80, 80)
    while True:
        zombijs.x = random.randint(20, PLATUMS - 65)
        zombijs.y = random.randint(50, AUGSTUMS - 65)
        if not zombijs.colliderect(drosibas_zona) and not zombijs.colliderect(moneta):
            break


# --- 3. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Ir sākusies zombija apokalipse, mēģini izdzīvot!")

pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
mazais_fonts = pygame.font.SysFont("Arial", 16)

speletajs = pygame.Rect(280, 180, 40, 40)
zombijs = pygame.Rect(250, 120, 45, 45)
moneta = pygame.Rect(0, 0, 25, 25)

jauna_zombija_vieta(zombijs, speletajs, moneta)
jauna_monetas_vieta(moneta, speletajs, zombijs)

punkti = 0
uzvaret = False

# --- 4. GALVENAIS SPĒLES CIKLS ---
darbojas = True

while darbojas:

    # A) Notikumu pārbaude
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False
        
        if notikums.type == pygame.KEYDOWN and uzvaret:
            if notikums.key == pygame.K_SPACE:
                punkti = 0
                uzvaret = False
                speletajs.topleft = (280, 180)
                jauna_zombija_vieta(zombijs, speletajs, moneta)
                jauna_monetas_vieta(moneta, speletajs, zombijs)

    # B) Kustība (gan spēlētāja, gan zombija)
    if not uzvaret:
        taustini = pygame.key.get_pressed()

        if taustini[pygame.K_LEFT] and speletajs.left > 0:
            speletajs.x -= ATRUMS
        if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
            speletajs.x += ATRUMS
        if taustini[pygame.K_UP] and speletajs.top > 0:
            speletajs.y -= ATRUMS
        if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
            speletajs.y += ATRUMS

        # --- SARKANĀ ZOMBIJA KUSTĪBA UN ATLEKŠANA NO MALĀM ---
        zombijs.x += zombija_atrums_x
        zombijs.y += zombija_atrums_y

        # Ja pieskaras kreisajai vai labajai malai, maina X virzienu
        if zombijs.left <= 0 or zombijs.right >= PLATUMS:
            zombija_atrums_x = -zombija_atrums_x

        # Ja pieskaras augšējai vai apakšējai malai, maina Y virzienu
        if zombijs.top <= 0 or zombijs.bottom >= AUGSTUMS:
            zombija_atrums_y = -zombija_atrums_y

        # C) Monētas savākšana
        if speletajs.colliderect(moneta):
            punkti += 1
            jauna_monetas_vieta(moneta, speletajs, zombijs)

        # D) Sadursme ar zombiju
        if speletajs.colliderect(zombijs):
            if punkti > 0:
                punkti -= 1
            jauna_zombija_vieta(zombijs, speletajs, moneta)

        # E) Uzvaras pārbaude
        if punkti >= MERKIS:
            uzvaret = True

    # F) Zīmēšana uz ekrāna
    ekrans.fill(FONA_KRASA)
    
    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)
    pygame.draw.ellipse(ekrans, MONETAS_KRASA, moneta)

    # Zombija ķermenis un acis (acis kustēsies līdzi zombijs.x un zombijs.y)
    pygame.draw.rect(ekrans, ZOMBIJA_KRASA, zombijs)
    pygame.draw.circle(ekrans, (255, 255, 255), (zombijs.x + 12, zombijs.y + 12), 5)
    pygame.draw.circle(ekrans, (255, 255, 255), (zombijs.x + 32, zombijs.y + 12), 5)
    pygame.draw.circle(ekrans, (0, 0, 0), (zombijs.x + 12, zombijs.y + 12), 2)
    pygame.draw.circle(ekrans, (0, 0, 0), (zombijs.x + 32, zombijs.y + 12), 2)
    
    # Punktu attēlošana un UX norāde
    teksts = fonts.render(f"Punkti: {punkti}/{MERKIS}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    norade1 = mazais_fonts.render("Savāc 10 punktus, noķerot dzelteno punktiņu,", True, (200, 210, 200))
    norade1_rect = norade1.get_rect(center=(PLATUMS // 2, AUGSTUMS - 35))
    ekrans.blit(norade1, norade1_rect)

    norade2 = mazais_fonts.render("bet izvairies no sarkanā zombija – tu to vari!", True, (200, 210, 200))
    norade2_rect = norade2.get_rect(center=(PLATUMS // 2, AUGSTUMS - 16))
    ekrans.blit(norade2, norade2_rect)


    # G) Uzvaras paziņojums
    if uzvaret:
        uzvara = fonts.render("TU UZVARĒJI!, MALACIS", True, (100, 255, 100))
        uzvara_rect = uzvara.get_rect(center=(PLATUMS // 2, AUGSTUMS // 2 - 15))
        ekrans.blit(uzvara, uzvara_rect)

        atkartot = mazais_fonts.render("Nospied SPACE, lai spēlētu vēlreiz", True, TEKSTA_KRASA)
        atkartot_rect = atkartot.get_rect(center=(PLATUMS // 2, AUGSTUMS // 2 + 20))
        ekrans.blit(atkartot, atkartot_rect)
   
    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
pygame.quit()
