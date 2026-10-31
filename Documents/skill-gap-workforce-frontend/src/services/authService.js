import api from'./api.js';
export const authService={login:credentials=>api.post('/auth/login',credentials),register:profile=>api.post('/auth/register',profile),me:()=>api.get('/auth/me')};
