medida = float(input("Uma distancia em metros:"))

km = medida / 1000
hm = medida / 100
dam = medida / 10
m = medida * 1
dm = medida * 10
cm = medida * 100
mm = medida * 1000
print('A medida de {:.2f} m corresponde a {:.2f} km, {:.2f} hm, {:.2f} dam, {:.2f} m, {:.2f} dm, {:.2f} cm e {:.2f} mm'.format(medida, km, hm, dam, m, dm, cm , mm))