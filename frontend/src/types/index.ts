export interface User {
  id: number;
  username: string;
  email: string;
  first_name?: string;
  last_name?: string;
  role: 'admin' | 'editor' | 'viewer';
  avatar_url?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface Space {
  id: number;
  name: string;
  description?: string;
  key: string;
  is_private: boolean;
  creator: User;
  created_at: string;
  updated_at: string;
}

export interface Tag {
  id: number;
  name: string;
  description?: string;
  color: string;
  created_at: string;
}

export interface Document {
  id: number;
  title: string;
  content?: string;
  content_type: string;
  file_path?: string;
  file_name?: string;
  file_type?: string;
  file_size?: number;
  space_id: number;
  parent_id?: number;
  status: 'draft' | 'published' | 'archived';
  version: number;
  view_count: number;
  created_at: string;
  updated_at: string;
  creator: User;
  tags: Tag[];
}

export interface DocumentList {
  id: number;
  title: string;
  file_name?: string;
  file_type?: string;
  status: string;
  view_count: number;
  created_at: string;
  updated_at: string;
  creator: User;
}

export interface Comment {
  id: number;
  content: string;
  document_id: number;
  parent_id?: number;
  is_resolved: boolean;
  created_at: string;
  updated_at: string;
  user: User;
}

export interface Task {
  id: number;
  title: string;
  description?: string;
  status: 'todo' | 'in_progress' | 'done' | 'cancelled';
  priority: 'low' | 'medium' | 'high' | 'urgent';
  assignee_id?: number;
  creator_id: number;
  reviewer_id?: number;
  document_id?: number;
  space_id?: number;
  due_date?: string;
  completed_at?: string;
  created_at: string;
  updated_at: string;
  creator: User;
  assignee?: User;
}

export interface LoginForm {
  username_or_email: string;
  password: string;
}

export interface RegisterForm {
  username: string;
  email: string;
  password: string;
  first_name?: string;
  last_name?: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface ApiResponse<T> {
  data?: T;
  message?: string;
  error?: string;
}

export interface PaginationResponse<T> {
  documents?: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface SearchQuery {
  query: string;
  tags?: string[];
  space_id?: number;
  content_type?: string;
  status?: string;
  created_after?: string;
  created_before?: string;
  page?: number;
  page_size?: number;
}