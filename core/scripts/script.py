from ..models import Market, Products
def run():
    dokon1 = Market.objects.create(nomi="Anor market", manzili='Ynunusobod')
    dokon2 = Market.objects.create(nomi="Grand", manzili='Chilonzor')
    dokon3 = Market.objects.create(nomi="Makro", manzili='Sergili')


    dokon1.mahsulotlar.create(nomi='Olma', narxi=8000)
    dokon1.mahsulotlar.create(nomi='Banan', narxi=20000)
    dokon1.mahsulotlar.create(nomi='Uzum', narxi=40000)

    dokon2.mahsulotlar.create(nomi='Non', narxi=5000)
    dokon2.mahsulotlar.create(nomi='Sut', narxi=12000)
    dokon2.mahsulotlar.create(nomi='Tuxum', narxi=18000)

    dokon3.mahsulotlar.create(nomi='Guruch', narxi=9000)
    dokon3.mahsulotlar.create(nomi='Yog', narxi=10000)
    dokon3.mahsulotlar.create(nomi='Shakar', narxi=11000)
    dokon3.mahsulotlar.create(nomi='Tuz', narxi=3000)