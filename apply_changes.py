#!/usr/bin/env python3
"""Dovira patch.  Usage:  python3 apply_changes.py index.html

Makes index.html.bak, then edits index.html in place:
  1. "Режим пародії" -> "Режим Мему" (UI, toasts, messages, EN translations)
  2. New demo citizen Олександр Тінгаєв (images/Tingaev.jpg) with a dedicated id.
     The demo button now loads him by id and re-creates/undeletes him if needed.
  3. Admin gets images/admin.jpg in the normal app (Menu screen)
  4. Bug fixes: users created via sign-up / admin form could not log in again;
     admin add/edit citizen crashed (variable used before init);
     vehicle card hidden for users with explicit docs; JSON import regexes double-escaped.
If any required anchor is missing the script stops and changes nothing.
"""
import re
import shutil
import sys

path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(path, encoding='utf-8', newline='').read()


def rep(old, new, n=None):
    """Replace old->new. n = exact expected count (None = at least one)."""
    global s
    c = s.count(old)
    if c == 0 or (n is not None and c != n):
        sys.exit(f'STOP: expected {n or ">=1"} match(es), found {c} for:\n  {old[:100]}\nNothing was changed.')
    s = s.replace(old, new)


# ---------- 2 + 3: demo user, admin photo ----------
rep(r'''const ADMIN={...mk(5000),id:'admin',''',
    r'''const DEMO_ID='demo-user',DEMO_EMAIL='tingaev@demo.ua',DEMO_PHOTO='./images/Tingaev.jpg',ADMIN_PHOTO='./images/admin.jpg';
const demoUser=()=>({...mk(2002,hash('demo-tingaev')),id:DEMO_ID,name:'Олександр',surname:'Тінгаєв',email:DEMO_EMAIL,pass:'demo1234',role:'citizen',sex:'m',dob:'1995-05-20',city:'Київ',photo:DEMO_PHOTO,status:'verified',flags:[],docs:['id','tax','dl','veh','zp','mil','med']});
const ADMIN={...mk(5000),id:'admin',photo:ADMIN_PHOTO,''', 1)

rep(r'''this.base.forEach(u=>Object.assign(u,this.patch[u.id]));''',
    r'''this.base.push(demoUser());this.base.forEach(u=>Object.assign(u,this.patch[u.id]));Object.assign(this.base.find(u=>u.id===DEMO_ID),{email:DEMO_EMAIL,role:'citizen'});''', 1)

rep(r'''async listCitizens({q='',status='',page=0,size=15}){await this.ready;''',
    r'''async ensureDemo(){await this.ready;if(this.del.has(DEMO_ID)){this.del.delete(DEMO_ID);await this.persist('db_del',[...this.del])}return this.getCitizen(DEMO_ID)}
 async listCitizens({q='',status='',page=0,size=15}){await this.ready;''', 1)

rep(r'''async listCitizens({q='',status='',page=0,size=15}){let p=''',
    r'''async ensureDemo(){return await this.getCitizen(DEMO_ID)||await this.createCitizen(demoUser())}
 async listCitizens({q='',status='',page=0,size=15}){let p=''', 1)

rep(r'''else if(a=='demo'){const u=await db.findByEmail(v=='a'?'admin@demo.ua':'olena@demo.ua');u?login(u):toast('Демо-акаунт не знайдено в цій базі.')}''',
    r'''else if(a=='demo'){try{const u=v=='a'?await db.findByEmail('admin@demo.ua'):await db.ensureDemo();u?login(u):toast('Демо-акаунт не знайдено в цій базі.')}catch(err){toast('Помилка бази даних: '+err.message)}}''', 1)

rep(r'''if(id==='admin'||id===S.u?.id)throw new Error('Цей акаунт видалити не можна.')''',
    r'''if(id==='admin'||id===DEMO_ID||id===S.u?.id)throw new Error('Цей акаунт видалити не можна.')''', 2)

rep(r'''${canDeleteCitizen()&&u.id!=='admin'?''',
    r'''${canDeleteCitizen()&&u.id!=='admin'&&u.id!==DEMO_ID?''', 1)

rep('olena@demo.ua / demo1234', 'tingaev@demo.ua / demo1234', 3)  # login hint + its EN translation

# ---------- 1: Режим пародії -> Режим Мему ----------
rep('Режим пародії', 'Режим Мему')
rep('режимі пародії', 'режимі мему')
rep('Забанити (пародія)', 'Забанити (мем)')
rep('Блокування (пародія)', 'Блокування (мем)')
rep('Tingaev Mode', 'Meme Mode')
rep('Tingaev mode', 'Meme mode')

# ---------- 4: bug fixes ----------
# sign-up / admin-created users stored salt+hash instead of passHash+passSalt -> could never log in again
rep(r'''async function hashPin(''',
    r'''const pwFields=async p=>{const h=await hashPassword(p);return{passHash:h.hash,passSalt:h.salt}};
async function hashPin(''', 1)
rep(r'''...(await hashPassword(pw))''', r'''...(await pwFields(pw))''', 1)
rep(r'''id:'u'+Date.now(),...h,status:'verified',flags:[]}''',
    r'''id:'u'+Date.now(),passHash:h.hash,passSalt:h.salt,status:'verified',flags:[]}''', 1)

# admin "add/edit citizen": `p` was read inside its own initializer (ReferenceError)
rep(r'''docs:[...document.querySelectorAll('.dk:checked')].map(x=>x.value).filter(k=>eligible({...e.base,...p},k,[]).ok)};''',
    r'''docs:[...document.querySelectorAll('.dk:checked')].map(x=>x.value)};p.docs=p.docs.filter(k=>eligible({...e.base,...p},k,p.docs).ok);''', 1)

# vehicle certificate was always dropped for users with an explicit docs list (it needs the licence)
rep(r'''if(u.docs)return u.docs.filter(k=>eligible(u,k,[]).ok);''',
    r'''if(u.docs)return u.docs.filter(k=>eligible(u,k,u.docs).ok);''', 1)

# JSON import validation used \\d (literal backslash) so every row was rejected
fixed = s.count('\\\\d')
s = s.replace('\\\\d', '\\d')

left = set(re.findall(r'пародi\w*', s))
shutil.copyfile(path, path + '.bak')
open(path, 'w', encoding='utf-8', newline='').write(s)
print(f'Done. Backup: {path}.bak  (regex fixes: {fixed})')
if left:
    print('Heads-up, still mentions:', left)
print('Make sure images/admin.jpg and images/Tingaev.jpg exist (Tingaev.jpg is case-sensitive on most hosts).')
print('Demo login: tingaev@demo.ua / demo1234')