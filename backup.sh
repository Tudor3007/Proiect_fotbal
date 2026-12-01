#!/bin/bash
export PGPASSWORD=qwerty
PGDUMP=/Library/PostgreSQL/18/bin/pg_dump

rm -f backup.sql
echo "Realizam backup-ul tabelelor"

for t in brand categorie magazin produs raion disponibilin
do
  echo "Tabelul echipament_fotbal_$t"
  $PGDUMP --column-inserts --data-only -h localhost -U tudor_django -p 5432 -d goal_gear -t django.echipament_fotbal_$t >> backup.sql
done

unset PGPASSWORD
echo "Gata: backup.sql"
