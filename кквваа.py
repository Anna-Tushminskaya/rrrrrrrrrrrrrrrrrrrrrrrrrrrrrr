import wrap,random
wrap.world.create_world(1000,600)

x1=random.randint(0,1000)
y1=random.randint(0,600)
wrap.sprite.add('pacman',x1,y1)
x2=random.randint(0,1000)
y2=random.randint(0,600)
wrap.sprite.add('pacman',x2,y2)
x3=random.randint(0,1000)
y3=random.randint(0,600)
wrap.sprite.add('pacman',x3,y3)
pr1=wrap.sprite.add('pacman',550,300,'enemy_blue_down2')
pr2=wrap.sprite.add('pacman',550,300,'enemy_blue_down2')
pr3=wrap.sprite.add('pacman',550,300,'enemy_blue_down2')
pacman=wrap.sprite.add('pacman',500,300,'player2')



wrap.sprite.add_text('tochka1',x1,y1-30,text_color=[255,27,166])
wrap.sprite.add_text('tochka2',x2,y2-30,text_color=[27,255,166])
wrap.sprite.add_text('tochka3',x3,y3-30,text_color=[27,166,255])
wrap.actions.move_to(pr1,x1,y1)
wrap.sprite.set_costume(pr1,'enemy_ill_white1')
wrap.actions.move_to(pr2,x2,y2)
wrap.sprite.set_costume(pr2,'enemy_ill_white1')
wrap.actions.move_to(pr3,x3,y3)
wrap.sprite.set_costume(pr3,'enemy_ill_white1')
wrap.sprite.set_angle_to_point(pacman,500,y1)
wrap.actions.move_to(pacman,500,y1)
wrap.sprite.set_angle_to_point(pacman,x1,y1)
wrap.actions.move_to(pacman,x1,y1)

wrap.sprite.hide(pr1)
wrap.sprite.set_angle_to_point(pacman,x1,y2)
wrap.actions.move_to(pacman,x1,y2)
wrap.sprite.set_angle_to_point(pacman,x2,y2)
wrap.actions.move_to(pacman,x2,y2)
wrap.sprite.hide(pr2)
wrap.sprite.set_angle_to_point(pacman,x2,y3)
wrap.actions.move_to(pacman,x2,y3)
wrap.sprite.set_angle_to_point(pacman,x3,y3)
wrap.actions.move_to(pacman,x3,y3)

wrap.sprite.hide(pr3)
wrap.sprite.set_angle_to_point(pacman,x3,300)
wrap.actions.move_to(pacman,x3,300)
wrap.sprite.set_angle_to_point(pacman,500,300)
wrap.actions.move_to(pacman,500,300)

wrap.sprite.set_angle(pacman,90)





















