begin;
delete from user_recipe_books where id::text like '5a3b1e00-0000-4000-8000-%';
delete from recipes where id::text like '5a3b1e00-0000-4000-8000-%';
delete from users where id::text like '5a3b1e00-0000-4000-8000-%';
commit;
