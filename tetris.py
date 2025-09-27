import pygame , random
Game_Window = pygame.display.set_mode((900,900))
pygame.display.set_caption("Block Game")

# Variable
Game_on = True
fps=3
clock=pygame.time.Clock()
lst_block_placed=[]
is_block_active = False
for x in range(0,930,30):
    lst_block_placed.append([x,900,30,30])

while Game_on:
    pos_x=0
    Game_Window.fill((255,255,255))
    # Making blocks
    for x in range(0,900,30):
        pygame.draw.line(Game_Window , (0,0,0) , (x,0),(x,900))
        pygame.draw.line(Game_Window , (0,0,0) , (0,x),(900,x))

    # Position for block
    if  not is_block_active:
        lst=[[[0,0,30,30]],[[0,0,30,30],[30,0,30,30]],[[-30,0,30,30],[0,0,30,30],[30,0,30,30]],[[-30,0,30,30],[0,0,30,30],[30,0,30,30],[60,0,30,30]],[[-60,0,30,30],[-30,0,30,30],[0,0,30,30],[30,0,30,30],[60,0,30,30]],[[0,0,30,30],[0,-30,30,30],[30,0,30,30],[-30,0,30,30],[0,30,30,30]],[[0,0,30,30],[0,-30,30,30],[30,0,30,30],[-30,0,30,30]],[[0,0,30,30],[0,-30,30,30],[30,0,30,30]],[[0,0,30,30],[0,-30,30,30],[30,0,30,30],[0,-60,30,30],[60,0,30,30]]]
        for x in range(4):
            lst_2=[]
            for y in range(0,x+2):
                for z in range(0,x+2):
                    lst_2.append([0+(y*30),0+(z*30),30,30])
            lst.append(lst_2)
        pos_x = random.randint(0,29)*30
        p=random.randint(0,12)
        active_block = lst[p]
        color = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
        is_block_active = True
    append_on=False

    # Handeling Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Game_on = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                pos_x=-30
            if event.key == pygame.K_RIGHT:
                pos_x=30
            if event.key == pygame.K_SPACE:
                fps=30
            if event.key == pygame.K_n:
                is_block_active = False                               
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_SPACE:
                fps=3
                
    # Handeling block
    for block in active_block:
        block[0] = block[0]+pos_x
        block[1] = block[1]+30
        if block[0]>870:
            for c in active_block:
                c[0]=c[0]-30
        if block[0]<0:
            for c in active_block:
                c[0]=c[0]+30
    for block in active_block:
        for p_block in lst_block_placed:
            if block[0]==p_block[0] and block[1]+30==p_block[1] and not append_on:
                lst_block_placed+=active_block
                append_on=True
                is_block_active=False        

    for block in active_block:
        pygame.draw.rect(Game_Window , color,block)
    for p_block in lst_block_placed:
        pygame.draw.rect(Game_Window , (0,0,0) , p_block)

    pygame.display.update()
    clock.tick(fps)
pygame.QUIT
quit()