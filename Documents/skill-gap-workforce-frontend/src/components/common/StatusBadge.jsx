import React from'react';
export default function StatusBadge({level,children}){return <span className={`risk-badge ${String(level||'medium').toLowerCase()}`}>{children||level}</span>}
