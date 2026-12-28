import { Alert, Button, Card, Checkbox, Space, Typography } from 'antd';
import { DownloadOutlined } from '@ant-design/icons';

const guide = 'https://www.aad.org/public/everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products';
const patchTest = 'Test one new product on a small area twice daily for 7–10 days. Follow label directions for rinse-off products. Wash off and stop if irritation occurs.';

function makeRoutine({ skinType, concerns = [] }) {
  const sensitive = skinType === 'sensitive' || concerns.includes('sensitivity') || concerns.includes('redness');
  const dry = skinType === 'dry' || concerns.includes('dryness');
  const oily = skinType === 'oily' || concerns.includes('oiliness') || concerns.includes('acne');
  const cleanser = sensitive || dry ? 'Gentle fragrance-free, non-foaming cleanser' : 'Mild cleanser with lukewarm water';
  const moisturizer = dry ? 'Fragrance-free moisturizing cream on damp skin' :
    oily ? 'Lightweight, non-comedogenic moisturizer' : 'Gentle fragrance-free moisturizer';
  const protection = concerns.includes('hyperpigmentation') ?
    'Tinted broad-spectrum SPF 30+ sunscreen with iron oxides' : 'Broad-spectrum SPF 30+ sunscreen';
  return {
    Morning: [cleanser, moisturizer, protection],
    Evening: [cleanser, moisturizer],
    'Weekly check-in': [
      'Record any dryness, redness or discomfort and the products you introduced.',
      sensitive ? 'Avoid scrubs and fragranced products. Discuss persistent irritation with a dermatologist.' :
        'Review how your skin feels before introducing another product.',
    ],
  };
}

export default function ResultsStep({ data, onPrevious }) {
  const { skinType, primaryConcern, concerns: selected = [] } = data.skinConcerns;
  const concerns = [...new Set([primaryConcern, ...selected].filter(Boolean))];
  const plan = makeRoutine({ skinType, concerns });
  const summary = [skinType, ...concerns].filter(Boolean).join(' · ');

  function download() {
    const lines = ['SkinIQ starter routine', summary, patchTest, guide];
    for (const [period, steps] of Object.entries(plan)) {
      lines.push(period + '\n' + steps.map(step => '[ ] ' + step).join('\n'));
    }
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([lines.join('\n\n')], { type: 'text/plain;charset=utf-8' }));
    link.download = 'SkinIQ-plan.txt';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  }

  return (
    <Space direction="vertical" size="large" style={{width: '100%'}}>
      <Typography.Title level={3}>Your starter routine</Typography.Title>
      <Typography.Text>Based on your answers · {summary}</Typography.Text>
      <Typography.Paragraph>These general suggestions use your reported skin type and concerns. Photos and medical history are excluded. Ask a dermatologist about persistent symptoms.</Typography.Paragraph>
      <Alert type="info" showIcon message="Before introducing a product"
        description={<>{patchTest} <a href={guide}>Read the AAD guide</a></>} />
      {Object.entries(plan).map(([period, steps]) => (
        <Card key={period} title={period}>
          <Space direction="vertical">
            {steps.map(step => <Checkbox key={step}>{step}</Checkbox>)}
          </Space>
        </Card>
      ))}
      <Typography.Text>Checkmarks last while this screen is open.</Typography.Text>
      <Space wrap>
        <Button onClick={onPrevious}>Edit answers</Button>
        <Button type="primary" icon={<DownloadOutlined />} onClick={download}>Download routine</Button>
      </Space>
    </Space>
  );
}
