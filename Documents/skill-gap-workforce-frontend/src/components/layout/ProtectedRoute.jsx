import React from'react';import{Navigate}from'react-router-dom';import{rolesFor}from'../../utils/roles.js';
export default function ProtectedRoute({user,path,children}){const key=path==='/'?'profile':path.slice(1);return(rolesFor[key]||[]).includes(user.role)?children:<Navigate replace to={user.role==='employee'?'/employee':user.role==='manager'?'/manager':'/hr'}/>}
