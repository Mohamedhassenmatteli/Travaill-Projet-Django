Étape A5 : Matrice de tests 401 / 403
# Compte Requête Attendu Observé 
1 Anonyme GET /api/expeditions/ 401  -> mon resultas avec la commande curl -i   http://localhost:8000/api/expeditions/ (401)
2 Token invalide GET avec Authorization: Token abc 401  
curl -i http://localhost:8000/api/expeditions/ -H "Authorization: Token abc" Resultas un code html de erreur (401)
3 chargeur_a GET /api/expeditions/ 200   curl -i http://localhost:8000/api/expeditions/
4 transporteur_a POST /api/expeditions/ 403  
5 chargeur_a POST valide 201, entreprise = A  
6 chargeur_a PATCH d'une expédition de chargeur_b 403  
7 chargeur_a PATCH de sa propre expédition 200 


Parce que si le token a une durée de vie de 5 minutes et qu'il est volé, le compte de l'utilisateur peut être piraté.
