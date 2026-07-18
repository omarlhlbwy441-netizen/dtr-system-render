export default function Home() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-900">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-white mb-4">DTR System</h1>
        <p className="text-gray-400">Microservices Architecture</p>
        <div className="mt-8 grid grid-cols-3 gap-4">
          {['Auth', 'Core', 'Analytics', 'Notification', 'Payment'].map(s => (
            <div key={s} className="bg-gray-800 p-4 rounded-lg">
              <p className="text-white font-medium">{s} Service</p>
              <p className="text-green-400 text-sm">Active</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
