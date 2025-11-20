import React, { useState } from 'react';
import { View, Text, TextInput, Button, Image } from 'react-native';
import * as Location from 'expo-location';
import * as ImagePicker from 'expo-image-picker';
import axios from 'axios';

export default function ReportScreen() {
  const [description, setDescription] = useState('');
  const [photo, setPhoto] = useState(null);
  const [location, setLocation] = useState(null);

  const pickImage = async () => {
    let result = await ImagePicker.launchImageLibraryAsync({ mediaTypes: ImagePicker.MediaTypeOptions.Images });
    if (!result.canceled) {
      setPhoto(result.uri);
    }
  };

  const getLocation = async () => {
    let { status } = await Location.requestForegroundPermissionsAsync();
    if (status !== 'granted') return;
    let loc = await Location.getCurrentPositionAsync({});
    setLocation(loc.coords);
  };

  const reportWaste = async () => {
    await getLocation();
    // You should also handle photo upload to Cloudinary and use the returned URL
    const res = await axios.post('http://localhost:5000/api/report/create', {
      description,
      photoUrl: photo, // after upload!
      latitude: location.latitude,
      longitude: location.longitude,
      citizenId: "user_id_here" // from login context
    });
    alert('Reported successfully!');
  };

  return (
    <View>
      <Text>Describe the waste heap:</Text>
      <TextInput value={description} onChangeText={setDescription} />
      <Button title="Pick a Photo" onPress={pickImage} />
      {photo && <Image source={{ uri: photo }} style={{ width: 200, height: 200 }} />}
      <Button title="Report" onPress={reportWaste} />
    </View>
  );
}