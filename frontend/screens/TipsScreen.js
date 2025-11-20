import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, Button, TextInput } from 'react-native';
import axios from 'axios';

export default function TipsScreen() {
  const [tips, setTips] = useState([]);
  const [newTip, setNewTip] = useState('');

  useEffect(() => {
    axios.get('http://localhost:5000/api/tips/all').then(res => setTips(res.data));
  }, []);

  const submitTip = async () => {
    await axios.post('http://localhost:5000/api/tips/create', { title: newTip });
    setNewTip('');
    // reload tips after submit
    const res = await axios.get('http://localhost:5000/api/tips/all');
    setTips(res.data);
  };

  return (
    <View>
      <FlatList
        data={tips}
        renderItem={({ item }) => <Text>{item.title}</Text>}
        keyExtractor={item => item._id}
      />
      <TextInput value={newTip} onChangeText={setNewTip} placeholder="Share your tip..." />
      <Button title="Submit Tip" onPress={submitTip} />
    </View>
  );
}