import axios from 'axios';
import type { 
  LoginForm, 
  RegisterForm, 
  AuthResponse, 
  User, 
  Document, 
  DocumentList,
  PaginationResponse,
  SearchQuery 
} from '../types';

const API_BASE_URL = '/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// 请求拦截器 - 添加认证token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth-storage');
  if (token) {
    try {
      const authData = JSON.parse(token);
      if (authData.state?.token) {
        config.headers.Authorization = `Bearer ${authData.state.token}`;
      }
    } catch (error) {
      console.error('解析token失败:', error);
    }
  }
  return config;
});

// 响应拦截器 - 处理错误
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token过期，清除本地存储并跳转到登录页
      localStorage.removeItem('auth-storage');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// 认证相关API
export const authAPI = {
  login: (data: LoginForm): Promise<AuthResponse> =>
    api.post('/auth/login', data).then((res) => res.data),
  
  register: (data: RegisterForm): Promise<User> =>
    api.post('/auth/register', data).then((res) => res.data),
  
  logout: (): Promise<void> =>
    api.post('/auth/logout').then((res) => res.data),
  
  getCurrentUser: (): Promise<User> =>
    api.get('/auth/me').then((res) => res.data),
};

// 文档相关API
export const documentAPI = {
  getDocuments: (params?: {
    space_id?: number;
    tag_ids?: string;
    status?: string;
    page?: number;
    page_size?: number;
  }): Promise<PaginationResponse<DocumentList>> =>
    api.get('/documents', { params }).then((res) => res.data),
  
  getDocument: (id: number): Promise<Document> =>
    api.get(`/documents/${id}`).then((res) => res.data),
  
  createDocument: (data: {
    title: string;
    content?: string;
    content_type?: string;
    space_id: number;
    parent_id?: number;
    tags?: number[];
  }): Promise<Document> =>
    api.post('/documents', data).then((res) => res.data),
  
  updateDocument: (id: number, data: {
    title?: string;
    content?: string;
    content_type?: string;
    space_id?: number;
    parent_id?: number;
    status?: string;
    tags?: number[];
  }): Promise<Document> =>
    api.put(`/documents/${id}`, data).then((res) => res.data),
  
  deleteDocument: (id: number): Promise<void> =>
    api.delete(`/documents/${id}`).then((res) => res.data),
  
  uploadFile: (id: number, file: File): Promise<Document> => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post(`/documents/${id}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    }).then((res) => res.data);
  },
};

// 搜索相关API
export const searchAPI = {
  search: (query: SearchQuery): Promise<PaginationResponse<DocumentList>> =>
    api.get('/search', { params: query }).then((res) => res.data),
};

export default api;