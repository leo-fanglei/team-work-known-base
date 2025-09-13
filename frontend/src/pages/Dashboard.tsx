import React from 'react';
import { Card, Row, Col, Typography, Statistic, Button, Space } from 'antd';
import {
  FileTextOutlined,
  PlusOutlined,
  EyeOutlined,
  UserOutlined,
} from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { useAuthStore } from '../store/auth';

const { Title, Paragraph } = Typography;

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  const user = useAuthStore((state) => state.user);

  const stats = [
    {
      title: '我的文档',
      value: 12,
      icon: <FileTextOutlined style={{ color: '#1890ff' }} />,
    },
    {
      title: '总浏览量',
      value: 245,
      icon: <EyeOutlined style={{ color: '#52c41a' }} />,
    },
    {
      title: '团队成员',
      value: 8,
      icon: <UserOutlined style={{ color: '#faad14' }} />,
    },
  ];

  const quickActions = [
    {
      title: '创建文档',
      description: '开始编写新的知识文档',
      action: () => navigate('/documents/new'),
      icon: <PlusOutlined />,
    },
    {
      title: '浏览文档',
      description: '查看所有可用的文档',
      action: () => navigate('/documents'),
      icon: <FileTextOutlined />,
    },
  ];

  return (
    <div>
      <div style={{ marginBottom: 24 }}>
        <Title level={2}>
          欢迎回来，{user?.first_name || user?.username}！
        </Title>
        <Paragraph>
          这里是您的知识库工作台，您可以创建、管理和分享团队知识。
        </Paragraph>
      </div>

      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        {stats.map((stat, index) => (
          <Col xs={24} sm={8} key={index}>
            <Card>
              <Statistic
                title={stat.title}
                value={stat.value}
                prefix={stat.icon}
              />
            </Card>
          </Col>
        ))}
      </Row>

      <Row gutter={[16, 16]}>
        <Col xs={24} lg={12}>
          <Card title="快速操作">
            <Space direction="vertical" style={{ width: '100%' }}>
              {quickActions.map((action, index) => (
                <Card
                  key={index}
                  size="small"
                  hoverable
                  onClick={action.action}
                  style={{ cursor: 'pointer' }}
                >
                  <Card.Meta
                    avatar={action.icon}
                    title={action.title}
                    description={action.description}
                  />
                </Card>
              ))}
            </Space>
          </Card>
        </Col>

        <Col xs={24} lg={12}>
          <Card title="最近活动">
            <div style={{ textAlign: 'center', padding: '40px 0' }}>
              <Paragraph type="secondary">
                暂无最近活动
              </Paragraph>
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Dashboard;