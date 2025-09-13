import React from 'react';
import { Card, Typography } from 'antd';

const { Title } = Typography;

const DocumentList: React.FC = () => {
  return (
    <Card>
      <Title level={2}>文档列表</Title>
      <p>文档列表功能正在开发中...</p>
    </Card>
  );
};

export default DocumentList;