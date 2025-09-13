import React from 'react';
import { Card, Typography } from 'antd';

const { Title } = Typography;

const DocumentEdit: React.FC = () => {
  return (
    <Card>
      <Title level={2}>编辑文档</Title>
      <p>文档编辑功能正在开发中...</p>
    </Card>
  );
};

export default DocumentEdit;