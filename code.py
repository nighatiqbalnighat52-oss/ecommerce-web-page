from flet import*
def main(page:Page):
    page.title="Ecommerce"
    

    

    def page1(e):
        page.controls.clear()
        def place(e):
            def sho(e):
                page.add(Text("THE ORDER IS SUCCESSFULLY PLACED",color="green",size="40"))
            page.controls.clear()
            but=ElevatedButton(content=Text("PLACE ORDER",weight="bold",color="green"),on_click=sho)
            page.add(Container(Row([Button1,Button4,Button5,Button8 ,Button6],spacing=20,alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER),alignment=alignment.center,bgcolor="black" , padding=15))
            page.add(Container(Column([TextField(label=Text("TYPE PRODUCT NAME ",color="balck",weight="bold"),width=400),TextField(label=Text("QUANTITY",color="black",weight="bold"),width=400),but]),alignment=alignment.center))
            
            
        def lite(e):
            page.controls.clear()
            page.add(Container(Row([Button1,Button4,Button5,Button8 ,Button6],spacing=20,alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER),alignment=alignment.center,bgcolor="black" , padding=15))
            img1=Image(src=r"C:\\Users\\Abdullah\\Documents\\777.jpg",height=150,width=250,border_radius=40)
            img2=Image(src=r"C:\\Users\\Abdullah\\Documents\\11.jpg",height=150,width=250,border_radius=40)
            img3=Image(src=r"C:\Users\Abdullah\Documents\22.jpg",height=150,width=250,border_radius=40)
            img4=Image(src=r"C:\\Users\\Abdullah\\Documents\\33.jpg",height=150,width=250,border_radius=40)
            
            img5=Image(src=r"C:\\Users\\Abdullah\\Documents\\Razer-Blade-16-2025-Laptop-(front)-Reviewer-Photo-SOURCE-Luke-Larsen.webp",height=150,width=250,border_radius=40)

            page.add(Column([Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50)
                ]))
            
       
        def mobile(e):
            page.controls.clear()
            page.add(Container(Row([Button1,Button4,Button5,Button8,Button6],spacing=20,alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER),alignment=alignment.center,bgcolor="black" , padding=15))
            
            im1=image=Image(src=r"C:\\Users\\Abdullah\\Documents\\2222.jpg",height=170)
            img2=image=Image(src=r"C:\\Users\\Abdullah\\Documents\\4.jpg",height=170)
            img3=image=Image(src=r"C:\\Users\\Abdullah\\Documents\\5.jpg",height=170)
            page.add(Column([Row([
                Column([
                    im1,Text("IPHONE price(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("samsunge PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("REDME PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img2,Text("HONOR PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img3,Text("MOBILE PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text(" HONOR PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("HONOR PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img2,Text("mobile PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img3,Text("HONOR PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text(" TECNO PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("HONOR PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img3,Text("TECNO PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50)
                ],spacing=0))
          
        def laptop(e):
            page.controls.clear()
            page.add(Container(Row([Button1,Button4,Button5,Button8 ,Button6],spacing=20,alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER),alignment=alignment.center,bgcolor="black", padding=15))
            img1=Image(src=r"C:\\Users\\Abdullah\\Documents\\777.jpg",height=150,width=250,border_radius=40)
            img2=Image(src=r"C:\\Users\\Abdullah\\Documents\\11.jpg",height=150,width=250,border_radius=40)
            img3=Image(src=r"C:\Users\Abdullah\Documents\22.jpg",height=150,width=250,border_radius=40)
            img4=Image(src=r"C:\\Users\\Abdullah\\Documents\\33.jpg",height=150,width=250,border_radius=40)
            
            img5=Image(src=r"C:\\Users\\Abdullah\\Documents\\Razer-Blade-16-2025-Laptop-(front)-Reviewer-Photo-SOURCE-Luke-Larsen.webp",height=150,width=250,border_radius=40)

            page.add(Column([Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    img1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    img2,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    img3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    img4,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50)
                ]))
        def tblets(e):
            page.controls.clear()

            

            pi1=Image(src=r"C:\\Users\\Abdullah\\Documents\\t1.jpg")

            pi2=Image(src=r"C:\\Users\\Abdullah\\Documents\\t2.jpg")
            pi3=Image(src=r"C:\\Users\\Abdullah\\Documents\\t6.jpg")
            
            page.add(Container(Row([Button1,Button4,Button5,Button8,Button6],spacing=20,alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER),alignment=alignment.center,bgcolor="black", padding=15))
            page.add(Column([Row([
                Column([
                    pi2,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    pi1,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    pi3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    pi1,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    pi2,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    pi1,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    pi3,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    pi2,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50),
                Row([
                Column([
                    pi1,Text("ELITE BOOK PRICE(40,000)",color="black",size=20,weight="bold")
                ]),
                 Column([
                    pi3,Text("CHROME BOOK PRICE(54,000)",color="black",size=20,weight="bold")
                ])
                ,
                 Column([
                    pi2,Text("DELL LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),
                Column([
                    pi1,Text("hp LAPTOP PRICE(33,000)",color="black",size=20,weight="bold")
                ]),],spacing=50)
                ]))
          
        Button8=ElevatedButton(content=Text("MOBILES",color="black",size=15,weight="bold"),on_click=mobile,bgcolor="#e6961e",style=ButtonStyle(shape=RoundedRectangleBorder(radius=0)))
         
        Button6=ElevatedButton(content=Text("PLACE ORDER",color="black",size=15,weight="bold"),on_click=place,bgcolor="#e6961e",style=ButtonStyle(shape=RoundedRectangleBorder(radius=0)))
        Button1=ElevatedButton(content=Text("LAPTOPS",color="black",size=15,weight="bold"),on_click=laptop,bgcolor="#e6961e",style=ButtonStyle(shape=RoundedRectangleBorder(radius=0)),)

        
        Button4=ElevatedButton(content=Text("TABLETS",color="black",size=15,weight="bold"),on_click=tblets,style=ButtonStyle(shape=RoundedRectangleBorder(radius=0)),bgcolor="#e6961e",)
        Button5=ElevatedButton(content=Text("LITEBOOK",color="black",size=15,weight="bold"),on_click=lite,style=ButtonStyle(shape=RoundedRectangleBorder(radius=0)),bgcolor="#e6961e")    
        page.add(Container(Container(Row([Button1,Button4,Button5,Button8,Button6],alignment=MainAxisAlignment.CENTER,vertical_alignment=CrossAxisAlignment.CENTER,spacing=20),bgcolor="black",padding=15),alignment=alignment.top_center,expand=True))
        page.add(Container(Column([Image(src="C:\\Users\\Abdullah\\Documents\\t.jpg"),Text("SHOPE WITH US",size=30,weight="bold",width=300)]),alignment=alignment.center,expand=True))

    page.add(Stack(expand=True,controls=[
        Container(image=DecorationImage(src=r"C:\\Users\\Abdullah\\Documents\\Gemini_Generated_Image_jv9lgpjv9lgpjv9l.png",fit=ImageFit.COVER))
        ,Container(ElevatedButton(content=Text("GET STARTED",size=40 ,color="black" ),width=300,height=100,on_click=page1),alignment=alignment.bottom_left)
           
    ]))
    
    
    
    
app(target=main)