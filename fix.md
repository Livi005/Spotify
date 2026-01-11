Aquí tienes la lógica de reintentos para el refresh token con 5 intentos inmediatos + 5 intentos con delay de 2.5 segundos:

## **Lógica de Reintentos para Refresh Token**

```javascript
// En AuthService.js

// Función de reintentos específica para refresh token
async function retryRefreshTokenRequest(requestFn) {
  let lastError = null;
  const MAX_IMMEDIATE_RETRIES = 5;
  const MAX_DELAYED_RETRIES = 5;
  const DELAY_MS = 2500; // 2.5 segundos
  
  console.log('[REFRESH] Iniciando proceso de refresh con reintentos...');
  
  // FASE 1: 5 reintentos inmediatos
  for (let attempt = 1; attempt <= MAX_IMMEDIATE_RETRIES; attempt++) {
    try {
      console.log(`[REFRESH] Intento inmediato ${attempt}/${MAX_IMMEDIATE_RETRIES}`);
      return await requestFn();
    } catch (error) {
      lastError = error;
      console.log(`[REFRESH] Intento ${attempt} falló:`, {
        status: error.response?.status,
        message: error.message
      });
      
      // No hacemos break aquí - continuamos con los intentos independientemente del error
      if (attempt < MAX_IMMEDIATE_RETRIES) {
        console.log('[REFRESH] Continuando con siguiente intento inmediato...');
      }
    }
  }
  
  console.log('[REFRESH] Fase de intentos inmediatos terminada. Iniciando fase con delay...');
  
  // FASE 2: 5 reintentos con delay de 2.5 segundos
  for (let attempt = 1; attempt <= MAX_DELAYED_RETRIES; attempt++) {
    try {
      console.log(`[REFRESH] Esperando ${DELAY_MS}ms antes del intento ${attempt}/${MAX_DELAYED_RETRIES} con delay`);
      
      // Espera fija de 2.5 segundos
      await new Promise(resolve => {
        setTimeout(resolve, DELAY_MS);
      });
      
      console.log(`[REFRESH] Intento con delay ${attempt}/${MAX_DELAYED_RETRIES}`);
      return await requestFn();
    } catch (error) {
      lastError = error;
      console.log(`[REFRESH] Intento con delay ${attempt} falló:`, {
        status: error.response?.status,
        message: error.message
      });
      
      // Continuamos con el siguiente intento con delay
      if (attempt < MAX_DELAYED_RETRIES) {
        console.log(`[REFRESH] Esperando otros ${DELAY_MS}ms para el siguiente intento...`);
      }
    }
  }
  
  // Si llegamos aquí, todos los intentos fallaron
  console.error('[REFRESH] ❌ TODOS LOS REINTENTOS FALLARON (5 inmediatos + 5 con delay)');
  console.error('[REFRESH] Último error:', lastError);
  
  throw lastError || new Error('Refresh token falló después de todos los reintentos');
}

// Método refreshToken mejorado
async function refreshTokenWithRetry() {
  const refreshToken = this.getRefreshToken();
  
  if (!refreshToken) {
    console.error('[REFRESH] No hay refresh token disponible');
    throw new Error('No hay refresh token disponible');
  }
  
  console.log('[REFRESH] Token actual (inicio):', refreshToken.substring(0, 20) + '...');
  
  // Definir la función de petición
  const refreshRequest = async () => {
    try {
      console.log('[REFRESH] Enviando petición de refresh...');
      
      const response = await axios.post(
        `${API_BASE_URL}/auth/token/refresh/`,
        { refresh: refreshToken },
        {
          headers: { 
            'Content-Type': 'application/json',
            'X-Retry-Attempt': new Date().getTime() // Identificador único para el intento
          },
          timeout: 30000, // 30 segundos timeout
          validateStatus: function (status) {
            // Considerar cualquier status como error manejable (para reintentos)
            return status >= 200 && status < 300;
          }
        }
      );
      
      const newAccess = response.data.access;
      console.log('[REFRESH] Token nuevo recibido:', newAccess.substring(0, 20) + '...');
      
      // Guardar el nuevo token
      this.setToken(newAccess);
      
      return newAccess;
      
    } catch (error) {
      console.error('[REFRESH] Error en petición:', {
        message: error.message,
        code: error.code,
        status: error.response?.status,
        data: error.response?.data
      });
      
      // Re-lanzar el error para que la lógica de reintentos lo maneje
      throw error;
    }
  };
  
  // Ejecutar con lógica de reintentos
  return retryRefreshTokenRequest(refreshRequest.bind(this));
}

// Método principal refreshToken
async function refreshToken() {
  try {
    return await refreshTokenWithRetry.call(this);
  } catch (error) {
    console.error('[REFRESH] ❌ ERROR FINAL: Refresh token falló completamente');
    
    // Limpiar tokens locales
    this.cleanupLocalStorage();
    
    // Lanzar error específico
    const finalError = new Error('La sesión ha expirado. Por favor, inicie sesión nuevamente.');
    finalError.code = 'SESSION_EXPIRED';
    finalError.originalError = error;
    
    throw finalError;
  }
}

// Método para limpiar localStorage
function cleanupLocalStorage() {
  console.log('[AUTH] Limpiando tokens del localStorage...');
  
  // Eliminar todos los tokens relacionados
  localStorage.removeItem('token');
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  localStorage.removeItem('user');
  localStorage.removeItem('auth_token');
  localStorage.removeItem('jwt_token');
  
  // También limpiar sessionStorage por si acaso
  sessionStorage.clear();
  
  console.log('[AUTH] Tokens eliminados exitosamente');
}

// En el export default de AuthService
export default {
  // ... otros métodos ...
  
  refreshToken: refreshToken,
  cleanupLocalStorage: cleanupLocalStorage,
  
  // ... otros métodos ...
};
```

## **Actualizar el Interceptor en ApiService.js**

```javascript
// En ApiService.js - Actualizar el interceptor de respuesta

apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    
    // Solo manejar errores 401 para endpoints que requieren autenticación
    if (error.response?.status === 401 && 
        !originalRequest._retry && 
        !originalRequest.url.includes('/auth/logout/')) {
      
      console.log('[INTERCEPTOR] Token expirado o inválido (401)');
      originalRequest._retry = true;
      
      try {
        console.log('[INTERCEPTOR] Intentando refresh token...');
        
        // Usar el nuevo método con reintentos
        const newAccess = await AuthService.refreshToken();
        
        console.log('[INTERCEPTOR] Refresh exitoso, actualizando headers');
        originalRequest.headers.Authorization = `Bearer ${newAccess}`;
        
        // Reintentar la petición original
        return apiClient(originalRequest);
        
      } catch (refreshError) {
        console.error('[INTERCEPTOR] ❌ Refresh falló después de todos los reintentos:', refreshError.message);
        
        // Limpiar tokens locales
        AuthService.cleanupLocalStorage();
        
        // Si es una petición de la página actual (no background), redirigir
        if (!originalRequest._isBackground) {
          console.log('[INTERCEPTOR] Redirigiendo a login...');
          
          // Usar setTimeout para evitar problemas de navegación síncrona
          setTimeout(() => {
            // Verificar si estamos en Vue Router
            if (window.$router) {
              window.$router.push('/login?session=expired');
            } else {
              window.location.href = '/login?session=expired';
            }
          }, 100);
        }
        
        // Rechazar la promesa con error específico
        const sessionError = new Error('Sesión expirada. Por favor, inicie sesión nuevamente.');
        sessionError.code = 'SESSION_EXPIRED';
        return Promise.reject(sessionError);
      }
    }
    
    // Para otros errores, rechazar normalmente
    return Promise.reject(error);
  }
);
```

## **Método de Logout Mejorado**

```javascript
// En AuthService.js - Método logout mejorado

async function logout() {
  try {
    console.log('[LOGOUT] Iniciando proceso de logout...');
    
    const refreshToken = this.getRefreshToken();
    
    // Siempre intentar logout en backend, pero no bloquear si falla
    if (refreshToken) {
      console.log('[LOGOUT] Enviando logout al backend...');
      
      // Intentar logout con timeout corto (no reintentar aquí)
      try {
        await Promise.race([
          apiClient.post('/auth/logout/', { refresh: refreshToken }),
          new Promise((_, reject) => 
            setTimeout(() => reject(new Error('Timeout logout backend')), 3000)
          )
        ]);
        
        console.log('[LOGOUT] Logout backend exitoso');
      } catch (backendError) {
        console.warn('[LOGOUT] Logout backend falló (continuando):', backendError.message);
        // Continuar con limpieza local aunque el backend falle
      }
    }
    
    // Limpieza local garantizada
    this.cleanupLocalStorage();
    
    console.log('[LOGOUT] Proceso de logout completado');
    
    // Redirigir a login
    setTimeout(() => {
      window.location.href = '/login';
    }, 100);
    
  } catch (error) {
    console.error('[LOGOUT] Error durante logout:', error);
    
    // Asegurar limpieza local incluso si hay error
    this.cleanupLocalStorage();
    
    // Forzar redirección
    window.location.href = '/login';
  }
}
```

Esta lógica garantiza:
1. **5 intentos inmediatos** seguidos sin delay
2. **5 intentos con delay** de 2.5 segundos entre cada uno
3. **Total: 10 intentos** antes de dar por fallado el refresh
4. **Funciona independientemente del error** (401, 500, timeout, network error, etc.)
5. **Limpieza garantizada** de tokens locales cuando todo falla
6. **Redirección automática** a login cuando la sesión expira completamente



















**Los tokens JWT se invalidan o causan errores en estos casos:**

## **Casos de invalidación/error del token:**

### 1. **EXPIRACIÓN (el más común)**
```javascript
// El token tiene fecha de expiración (exp claim)
// SimpleJWT por defecto:
ACCESS_TOKEN_LIFETIME = timedelta(minutes=5)  // Access token corto
REFRESH_TOKEN_LIFETIME = timedelta(days=7)   // Refresh token largo
```

### 2. **TOKEN MANIPULADO O FIRMA INVÁLIDA**
- Firma cambiada
- Payload alterado
- Algoritmo incorrecto

### 3. **BLACKLIST (LISTA NEGRA)**
```python
# Cuando haces token.blacklist() en logout
# El token se guarda en blacklist y se rechaza
```

### 4. **VERSIÓN DE REFRESH TOKEN INCREMENTADA**
```python
# Tu código: user.invalidate_refresh_tokens()
# Incrementa refresh_token_version
# Los tokens con versión vieja se rechazan
```

### 5. **USUARIO ELIMINADO O DESACTIVADO**
```python
# Si user.is_active = False
# O el usuario fue eliminado de la BD
```

## **Pero tu caso parece ser DIFERENTE:**

Basándome en tu descripción, **NO es que el token sea inválido**, sino que:

### **EL SERVIDOR NO ESTÁ LISTO PARA RESPONDER**

**Síntomas:**
1. Sistema distribuido con elección de líder
2. A veces el nodo líder no está disponible
3. La red se cae temporalmente
4. El servidor está iniciando/procesando

**Errores que ves:**
```
401 Unauthorized - Pero NO porque el token sea malo
503 Service Unavailable
504 Gateway Timeout
Network Error (sin conexión)
Connection refused
```

## **SOLUCIÓN: REINTENTOS INDEPENDIENTES DEL ERROR**

Aquí tienes la lógica **COMPLETA** de reintentos que **NO filtra por tipo de error**:

```javascript
// FUNCIÓN UNIVERSAL DE REINTENTOS (para CUALQUIER endpoint)
async function universalRetryRequest(requestFn, requestName = 'Request') {
  const MAX_IMMEDIATE_RETRIES = 5;
  const MAX_DELAYED_RETRIES = 5;
  const DELAY_MS = 2500;
  
  console.log(`[${requestName}] Iniciando con reintentos (5+5)`);
  
  let lastError = null;
  
  // FASE 1: 5 intentos INMEDIATOS (seguidos, sin delay)
  for (let attempt = 1; attempt <= MAX_IMMEDIATE_RETRIES; attempt++) {
    try {
      console.log(`[${requestName}] Intento inmediato ${attempt}/${MAX_IMMEDIATE_RETRIES}`);
      return await requestFn();
    } catch (error) {
      lastError = error;
      console.log(`[${requestName}] Intento ${attempt} falló:`, {
        status: error.response?.status,
        code: error.code,
        message: error.message,
        // NO filtramos por tipo de error - continuamos SIEMPRE
      });
      
      // Solo log, no break - CONTINUAMOS SIEMPRE
      if (attempt < MAX_IMMEDIATE_RETRIES) {
        console.log(`[${requestName}] Continuando al siguiente intento inmediato...`);
      }
    }
  }
  
  console.log(`[${requestName}] Fase 1 terminada. Iniciando Fase 2 con delay...`);
  
  // FASE 2: 5 intentos con DELAY de 2.5 segundos
  for (let attempt = 1; attempt <= MAX_DELAYED_RETRIES; attempt++) {
    try {
      console.log(`[${requestName}] Esperando ${DELAY_MS}ms antes del intento ${attempt}/${MAX_DELAYED_RETRIES}`);
      
      // Delay FIJO de 2.5 segundos
      await new Promise(resolve => setTimeout(resolve, DELAY_MS));
      
      console.log(`[${requestName}] Intento con delay ${attempt}/${MAX_DELAYED_RETRIES}`);
      return await requestFn();
    } catch (error) {
      lastError = error;
      console.log(`[${requestName}] Intento con delay ${attempt} falló:`, error.message);
      
      // Continuamos SIEMPRE, sin importar el error
      if (attempt < MAX_DELAYED_RETRIES) {
        console.log(`[${requestName}] Esperando otros ${DELAY_MS}ms...`);
      }
    }
  }
  
  // Si llegamos aquí, TODOS los intentos fallaron
  console.error(`[${requestName}] ❌ TODOS LOS REINTENTOS FALLARON (10 total)`);
  console.error(`[${requestName}] Último error:`, lastError);
  
  throw lastError || new Error(`${requestName} falló después de 10 intentos`);
}

// ------------------------------------------------------------
// API SERVICE MEJORADO (con reintentos para TODO)
// ------------------------------------------------------------

// 1. REFRESH TOKEN CON REINTENTOS UNIVERSALES
async function refreshTokenWithUniversalRetry() {
  const refreshToken = this.getRefreshToken();
  
  if (!refreshToken) {
    throw new Error('No hay refresh token');
  }
  
  console.log('[REFRESH] Usando reintentos universales (5+5)');
  
  const refreshRequest = async () => {
    try {
      const response = await axios.post(
        `${API_BASE_URL}/auth/token/refresh/`,
        { refresh: refreshToken },
        {
          headers: { 'Content-Type': 'application/json' },
          timeout: 15000, // 15 segundos timeout
          // NO usamos validateStatus - dejamos que cualquier status != 2xx lance error
        }
      );
      
      const newAccess = response.data.access;
      console.log('[REFRESH] Nuevo token recibido');
      this.setToken(newAccess);
      return newAccess;
      
    } catch (error) {
      // Aquí capturamos CUALQUIER error:
      // - 401 (token inválido)
      // - 500 (error interno servidor)
      // - Network Error (sin conexión)
      // - Timeout (servidor lento)
      // - etc.
      
      console.error('[REFRESH] Error capturado (será reintentado):', {
        type: error.constructor.name,
        status: error.response?.status,
        message: error.message
      });
      
      throw error; // Relanzamos para que la función universal lo maneje
    }
  };
  
  // Usar la función universal de reintentos
  return universalRetryRequest(refreshRequest.bind(this), 'REFRESH_TOKEN');
}

// 2. LOGOUT CON REINTENTOS UNIVERSALES
async function logoutWithUniversalRetry() {
  console.log('[LOGOUT] Iniciando logout con reintentos');
  
  const refreshToken = this.getRefreshToken();
  
  // Definir la función de logout
  const logoutRequest = async () => {
    try {
      if (refreshToken) {
        // Intentar logout en backend
        await axios.post(
          `${API_BASE_URL}/auth/logout/`,
          { refresh: refreshToken },
          {
            headers: { 'Content-Type': 'application/json' },
            timeout: 10000
          }
        );
        console.log('[LOGOUT] Backend respondió OK');
      }
      
      // Limpieza local (SIEMPRE se ejecuta)
      this.cleanupLocalStorage();
      console.log('[LOGOUT] LocalStorage limpiado');
      
      return { success: true };
      
    } catch (error) {
      console.error('[LOGOUT] Error en petición:', error.message);
      
      // AUNQUE EL BACKEND FALLE, hacemos limpieza local
      this.cleanupLocalStorage();
      console.log('[LOGOUT] LocalStorage limpiado (a pesar de error backend)');
      
      throw error; // Relanzamos para reintentos
    }
  };
  
  // Usar reintentos universales
  try {
    await universalRetryRequest(logoutRequest.bind(this), 'LOGOUT');
  } catch (finalError) {
    console.error('[LOGOUT] Falló después de todos los reintentos, pero localStorage ya está limpio');
  }
  
  // Redirigir SIEMPRE
  setTimeout(() => {
    window.location.href = '/login';
  }, 100);
}

// ------------------------------------------------------------
// API SERVICE GENERAL (para todas las peticiones)
// ------------------------------------------------------------

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' }
});

// Interceptor para AGREGAR token
apiClient.interceptors.request.use(
  (config) => {
    const token = AuthService.getToken();
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Interceptor de respuesta SIMPLIFICADO (sin lógica de refresh automático)
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // Solo logueamos el error, NO manejamos refresh aquí
    // El refresh se maneja en cada petición con reintentos
    console.log('[API] Error en petición:', error.response?.status);
    return Promise.reject(error);
  }
);

// ------------------------------------------------------------
// MÉTODOS API CON REINTENTOS UNIVERSALES
// ------------------------------------------------------------

export default {
  // MÉTODO GENÉRICO para CUALQUIER petición
  async requestWithRetry(method, url, data = null, config = {}) {
    const requestFn = async () => {
      switch (method.toLowerCase()) {
        case 'get':
          return await apiClient.get(url, { ...config, params: data });
        case 'post':
          return await apiClient.post(url, data, config);
        case 'patch':
          return await apiClient.patch(url, data, config);
        case 'put':
          return await apiClient.put(url, data, config);
        case 'delete':
          return await apiClient.delete(url, { ...config, data });
        default:
          throw new Error(`Método ${method} no soportado`);
      }
    };
    
    return universalRetryRequest(requestFn, `${method.toUpperCase()} ${url}`);
  },
  
  // MÉTODOS ESPECÍFICOS (ejemplos)
  getTracks(params = {}) {
    return this.requestWithRetry('get', '/tracks/', params);
  },
  
  createTrack(data) {
    return this.requestWithRetry('post', '/tracks/', data);
  },
  
  // AUTH METHODS
  login(credentials) {
    return this.requestWithRetry('post', '/auth/login/', credentials);
  },
  
  register(data) {
    return this.requestWithRetry('post', '/auth/register/', data);
  },
  
  // IMPORTANTE: Refresh token con la función específica
  refreshToken() {
    return refreshTokenWithUniversalRetry.call(AuthService);
  },
  
  // Logout con función específica
  logout() {
    return logoutWithUniversalRetry.call(AuthService);
  }
};
```

## **RESUMEN:**

**Tu problema NO es token inválido, es:**
- ✅ **Servidor no listo** (elección de líder en sistema distribuido)
- ✅ **Red temporalmente caída**
- ✅ **Servidor procesando/ocupado**

**Solución aplicada:**
1. **Reintentos UNIVERSALES** (5 inmediatos + 5 con delay)
2. **NO filtra por tipo de error** (401, 500, network, timeout, etc.)
3. **Funciona para TODOS los endpoints** (refresh, logout, API normal)
4. **Limpieza garantizada** aunque el backend falle

**Resultado esperado:**
- Si el servidor se recupera en ≤25 segundos (10 intentos), el usuario ni se entera
- Si el servidor NO se recupera, se hace logout limpio después de 25 segundos
- El usuario ve "sesión expirada" y se redirige a login