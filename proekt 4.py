import wrap,random



wrap.world.create_world(1000,700)
tt=random.randint(0,10)+100
print(tt)
clubnika= wrap.sprite.add("pacman",random.randint(50,950),random.randint(350,650),"item_strawberry")
pacman=wrap.sprite.add("pacman",random.randint(50,950),random.randint(50,350),"player2")
yk=wrap.sprite.get_y(clubnika)
xk= wrap.sprite.get_x(clubnika)
wrap.sprite.set_angle_to_point(pacman,xk,yk)
wrap.actions.move_to(pacman,xk,yk)
wrap.sprite.hide(clubnika)
xp=wrap.sprite.get_x(pacman)
yp=wrap.sprite.get_y(pacman)

d= wrap.sprite.add('mario-enemies',xp+random.randint(-100,100,) ,yp-100,'dragon_throw1')
xd=wrap.sprite.get_x(d)
yd=wrap.sprite.get_y(d)
wrap.sprite.set_angle_to_point(pacman,xd,yd)

ugol=wrap.sprite.get_angle(pacman)


wrap.sprite.set_angle(pacman,ugol+180)
wrap.actions.move_at_angle_dir(pacman,200)



















































































































